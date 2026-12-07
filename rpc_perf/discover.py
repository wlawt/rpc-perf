"""Discover deterministic historical Base mainnet fixtures at 30d, 90d, 180d, and 400d."""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any

from rpc_perf.client import RpcClient
from rpc_perf.config import (
    AGES_DAYS,
    BASE_BLOCK_TIME_SECONDS,
    BASE_USDC_ADDRESS,
    DEFAULT_FIXTURES_PATH,
    USDC_IMPL_SLOT,
    ERC20_TOTAL_SUPPLY_DATA,
)

EST = timezone(timedelta(hours=-5))


def _hex_to_int(value: str) -> int:
    return int(value, 16)


async def _find_block_at_age(
    client: RpcClient,
    anchor_block: int,
    anchor_ts: int,
    age_days: int,
) -> tuple[int, dict[str, Any]]:
    """Locate the Base block closest to anchor_ts - age_days * 86400."""
    target_ts = anchor_ts - age_days * 86400
    lo, hi = 1, anchor_block
    best_num = anchor_block
    best_delta = abs(anchor_ts - target_ts)

    # Binary search on block timestamp (works regardless of historical block-time changes)
    while lo <= hi:
        mid = (lo + hi) // 2
        res = await client.call("eth_getBlockByNumber", [hex(mid), False])
        if not res.ok or not isinstance(res.result, dict):
            raise RuntimeError(
                f"Failed to fetch block {mid} for age {age_days}d: {res.error_category}"
            )
        actual_ts = _hex_to_int(res.result["timestamp"])
        delta = abs(actual_ts - target_ts)
        if delta < best_delta:
            best_delta = delta
            best_num = mid
        if delta <= 10:
            break
        if actual_ts < target_ts:
            lo = mid + 1
        else:
            hi = mid - 1

    res = await client.call("eth_getBlockByNumber", [hex(best_num), True])
    if not res.ok or not isinstance(res.result, dict):
        raise RuntimeError(
            f"Failed to fetch full block {best_num} for age {age_days}d: {res.error_category}"
        )
    blk = res.result
    actual_num = _hex_to_int(blk["number"])
    return actual_num, blk


async def _extract_block_sample(
    client: RpcClient,
    block_num: int,
    blk: dict[str, Any] | None = None,
) -> dict[str, Any] | None:
    """Extract a deterministic fixture entry from one historical block.

    Returns None if the block has no suitable non-deposit transaction or logs.
    """
    if blk is None:
        res = await client.call("eth_getBlockByNumber", [hex(block_num), True])
        if not res.ok or not isinstance(res.result, dict):
            return None
        blk = res.result
    block_num = _hex_to_int(blk["number"])
    block_hex = hex(block_num)

    txs = blk.get("transactions") or []
    chosen_tx: dict[str, Any] | None = None
    for tx in txs:
        if not isinstance(tx, dict):
            continue
        # Skip OP-Stack deposit transactions (type 0x7e)
        if tx.get("type", "").lower() == "0x7e":
            continue
        if tx.get("to") and tx.get("from"):
            chosen_tx = tx
            if tx.get("input") and tx["input"] != "0x":
                break

    if chosen_tx is None:
        return None

    receipts_res = await client.call("eth_getBlockReceipts", [block_hex])
    if not receipts_res.ok or not isinstance(receipts_res.result, list):
        return None

    log_address: str | None = None
    for receipt in receipts_res.result:
        if not isinstance(receipt, dict):
            continue
        logs = receipt.get("logs") or []
        if logs and isinstance(logs[0], dict) and logs[0].get("address"):
            log_address = str(logs[0]["address"]).lower()
            break

    if log_address is None:
        return None

    return {
        "block_number": block_num,
        "block_number_hex": block_hex,
        "block_hash": str(blk["hash"]).lower(),
        "block_timestamp": _hex_to_int(blk["timestamp"]),
        "tx_count": len(txs),
        "tx_hash": str(chosen_tx["hash"]).lower(),
        "tx_index_hex": str(chosen_tx["transactionIndex"]).lower(),
        "sender_address": str(chosen_tx["from"]).lower(),
        "contract_address": BASE_USDC_ADDRESS,
        "storage_slot": USDC_IMPL_SLOT,
        "call_to": BASE_USDC_ADDRESS,
        "call_data": ERC20_TOTAL_SUPPLY_DATA,
        "log_address": log_address,
    }


async def _verify_nonzero_state(client: RpcClient, sample: dict[str, Any], age_days: int) -> None:
    """Ensure historical state reads return non-zero values at the pinned block."""
    block_hex = sample["block_number_hex"]
    checks = [
        ("eth_getCode", [sample["contract_address"], block_hex]),
        ("eth_getStorageAt", [sample["contract_address"], sample["storage_slot"], block_hex]),
        ("eth_call", [{"to": sample["call_to"], "data": sample["call_data"]}, block_hex]),
        ("eth_getTransactionCount", [sample["sender_address"], block_hex]),
    ]
    for method, params in checks:
        res = await client.call(method, params)
        if not res.ok or not isinstance(res.result, str):
            raise RuntimeError(f"State check {method} failed at {age_days}d: {res.error_category}")
        cleaned = res.result.lower().removeprefix("0x").lstrip("0")
        if not cleaned:
            raise RuntimeError(
                f"State check {method} returned zero/empty at {age_days}d block {block_hex}"
            )


async def discover_fixtures(
    reference_url: str,
    output_path: Path = DEFAULT_FIXTURES_PATH,
    pool_size: int = 5,
    max_rps: float = 5.0,
) -> dict[str, Any]:
    """Discover and write pinned historical fixtures for 30d, 90d, 180d, and 400d."""
    if pool_size < 1:
        raise ValueError("pool_size must be >= 1")

    async with RpcClient(reference_url, max_rps=max_rps) as client:
        await client.warmup()
        latest_res = await client.call("eth_getBlockByNumber", ["latest", False])
        if not latest_res.ok or not isinstance(latest_res.result, dict):
            raise RuntimeError(f"Failed to fetch latest block: {latest_res.error_category}")

        anchor_block = _hex_to_int(latest_res.result["number"])
        anchor_ts = _hex_to_int(latest_res.result["timestamp"])

        ages_data: dict[str, Any] = {}
        for age_days in AGES_DAYS:
            base_num, base_blk = await _find_block_at_age(client, anchor_block, anchor_ts, age_days)
            pool: list[dict[str, Any]] = []
            offset = 0
            max_scan = pool_size * 6
            while len(pool) < pool_size and offset < max_scan:
                cand_num = base_num + offset
                cand_blk = base_blk if offset == 0 else None
                sample = await _extract_block_sample(client, cand_num, cand_blk)
                if sample is not None:
                    pool.append(sample)
                offset += 1

            if not pool:
                raise RuntimeError(f"Could not find any suitable block near {base_num} ({age_days}d)")

            await _verify_nonzero_state(client, pool[0], age_days)

            actual_age_days = round((anchor_ts - pool[0]["block_timestamp"]) / 86400.0, 2)
            ages_data[f"{age_days}d"] = {
                "age_days": age_days,
                "actual_age_days": actual_age_days,
                "pool": pool,
            }

    now_utc = datetime.now(timezone.utc)
    now_est = now_utc.astimezone(EST)
    payload: dict[str, Any] = {
        "schema_version": 1,
        "network": "base-mainnet",
        "chain_id": 8453,
        "generated_at_utc": now_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "generated_at_est": now_est.strftime("%Y-%m-%dT%H:%M:%S-05:00"),
        "anchor_block": anchor_block,
        "anchor_block_hex": hex(anchor_block),
        "anchor_timestamp": anchor_ts,
        "pool_size": pool_size,
        "ages": ages_data,
    }

    output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = output_path.with_suffix(".json.tmp")
    tmp_path.write_text(json.dumps(payload, indent=2, sort_keys=False) + "\n", encoding="utf-8")
    tmp_path.replace(output_path)
    return payload


def load_fixtures(fixtures_path: Path = DEFAULT_FIXTURES_PATH) -> tuple[dict[str, Any], str]:
    """Load fixtures JSON and return (data, sha256_hex)."""
    if not fixtures_path.exists():
        raise FileNotFoundError(
            f"Fixtures file not found at {fixtures_path}. Run `rpc-perf discover` first."
        )
    raw = fixtures_path.read_bytes()
    return json.loads(raw.decode("utf-8")), hashlib.sha256(raw).hexdigest()
