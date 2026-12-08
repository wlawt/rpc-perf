"""Discover deterministic historical Base mainnet fixtures at 30d, 90d, 180d, and 400d."""

from __future__ import annotations

import hashlib
import json
import random
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from rpc_perf.client import RpcClient
from rpc_perf.config import (
    AGES_DAYS,
    BASE_USDC_ADDRESS,
    BASE_XEN_ADDRESSES,
    DEFAULT_FIXTURES_PATH,
    DEFAULT_POOL_SIZE,
    DEFAULT_POOL_STRIDE,
    DEFAULT_XEN_RATIO,
    DEFAULT_XEN_SCAN_RADIUS,
    ERC20_TOTAL_SUPPLY_DATA,
    USDC_IMPL_SLOT,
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
    non_deposit_txs: list[dict[str, Any]] = []
    chosen_tx: dict[str, Any] | None = None
    for tx in txs:
        if not isinstance(tx, dict):
            continue
        # Skip OP-Stack deposit transactions (type 0x7e)
        if tx.get("type", "").lower() == "0x7e":
            continue
        if tx.get("to") and tx.get("from"):
            non_deposit_txs.append(tx)
            if chosen_tx is None or (
                chosen_tx.get("input") in (None, "0x") and tx.get("input") not in (None, "0x")
            ):
                chosen_tx = tx

    if chosen_tx is None:
        return None

    receipts_res = await client.call("eth_getBlockReceipts", [block_hex])
    if not receipts_res.ok or not isinstance(receipts_res.result, list):
        return None

    gas_by_hash: dict[str, int] = {}
    log_address: str | None = None
    log_topic0: str | None = None
    for receipt in receipts_res.result:
        if not isinstance(receipt, dict):
            continue
        tx_h = str(receipt.get("transactionHash") or "").lower()
        gas_hex = receipt.get("gasUsed")
        if tx_h and isinstance(gas_hex, str):
            gas_by_hash[tx_h] = _hex_to_int(gas_hex)
        logs = receipt.get("logs") or []
        for log in logs:
            if not isinstance(log, dict):
                continue
            addr = log.get("address")
            topics = log.get("topics") or []
            if addr and topics and log_address is None:
                log_address = str(addr).lower()
                log_topic0 = str(topics[0]).lower()
                break

    if log_address is None or log_topic0 is None:
        return None

    # Pick highest-gas and lowest-gas non-deposit transactions for trace & receipt variation
    ranked = sorted(
        non_deposit_txs,
        key=lambda t: gas_by_hash.get(str(t["hash"]).lower(), 0),
    )
    low_gas_tx = ranked[0]
    high_gas_tx = ranked[-1]

    sender = str(chosen_tx["from"]).lower()
    alt_sender = sender
    for tx in non_deposit_txs:
        cand_sender = str(tx["from"]).lower()
        if cand_sender != sender:
            alt_sender = cand_sender
            break

    block_contract = BASE_USDC_ADDRESS
    for tx in non_deposit_txs:
        if tx.get("input") and tx["input"] != "0x" and tx.get("to"):
            cand_to = str(tx["to"]).lower()
            if cand_to != BASE_USDC_ADDRESS:
                block_contract = cand_to
                break

    return {
        "block_number": block_num,
        "block_number_hex": block_hex,
        "block_hash": str(blk["hash"]).lower(),
        "block_timestamp": _hex_to_int(blk["timestamp"]),
        "tx_count": len(txs),
        "tx_hash": str(chosen_tx["hash"]).lower(),
        "tx_index_hex": str(chosen_tx["transactionIndex"]).lower(),
        "tx_high_gas_hash": str(high_gas_tx["hash"]).lower(),
        "tx_high_gas_index_hex": str(high_gas_tx["transactionIndex"]).lower(),
        "tx_high_gas_used": gas_by_hash.get(str(high_gas_tx["hash"]).lower(), 0),
        "tx_low_gas_hash": str(low_gas_tx["hash"]).lower(),
        "tx_low_gas_index_hex": str(low_gas_tx["transactionIndex"]).lower(),
        "tx_low_gas_used": gas_by_hash.get(str(low_gas_tx["hash"]).lower(), 0),
        "sender_address": sender,
        "alt_sender_address": alt_sender,
        "contract_address": BASE_USDC_ADDRESS,
        "block_contract_address": block_contract,
        "storage_slot": USDC_IMPL_SLOT,
        "call_to": BASE_USDC_ADDRESS,
        "call_data": ERC20_TOTAL_SUPPLY_DATA,
        "log_address": log_address,
        "log_topic0": log_topic0,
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


async def _discover_xen_blocks(
    client: RpcClient,
    base_num: int,
    scan_radius: int = DEFAULT_XEN_SCAN_RADIUS,
    min_heavy_blocks: int = 0,
) -> list[tuple[int, int]]:
    """Find blocks with XEN activity near base_num, expanding outward from base_num."""
    counts: Counter[int] = Counter()
    chunk = 2000
    # Expand outward from base_num so we find nearby XEN blocks quickly without scanning all chunks
    offsets: list[int] = [0]
    step = chunk
    while step <= scan_radius:
        offsets.append(-step)
        offsets.append(step)
        step += chunk
    for off in offsets:
        lo = max(1, base_num + off)
        hi = lo + chunk - 1
        res = await client.call(
            "eth_getLogs",
            [{"fromBlock": hex(lo), "toBlock": hex(hi), "address": list(BASE_XEN_ADDRESSES)}],
        )
        if res.ok and isinstance(res.result, list):
            for log in res.result:
                if isinstance(log, dict) and log.get("blockNumber"):
                    counts[_hex_to_int(str(log["blockNumber"]))] += 1
        if min_heavy_blocks > 0:
            heavy = sum(1 for c in counts.values() if c >= 50)
            if heavy >= min_heavy_blocks:
                break
    return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))


async def discover_fixtures(
    reference_url: str,
    output_path: Path = DEFAULT_FIXTURES_PATH,
    pool_size: int = DEFAULT_POOL_SIZE,
    pool_stride: int = DEFAULT_POOL_STRIDE,
    xen_ratio: float = DEFAULT_XEN_RATIO,
    xen_scan_radius: int = DEFAULT_XEN_SCAN_RADIUS,
    max_rps: float = 5.0,
) -> dict[str, Any]:
    """Discover and write pinned historical fixtures for 30d, 90d, 180d, and 400d."""
    if pool_size < 1:
        raise ValueError("pool_size must be >= 1")
    if pool_stride < 1:
        raise ValueError("pool_stride must be >= 1")
    if not (0.0 <= xen_ratio <= 1.0):
        raise ValueError("xen_ratio must be in [0.0, 1.0]")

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
            xen_target = int(round(pool_size * xen_ratio))
            xen_pool: list[dict[str, Any]] = []
            random_pool: list[dict[str, Any]] = []
            seen_blocks: set[int] = set()

            if xen_target > 0:
                xen_candidates = await _discover_xen_blocks(
                    client, base_num, xen_scan_radius, min_heavy_blocks=xen_target * 2
                )
                for cand_num, xen_logs in xen_candidates:
                    if len(xen_pool) >= xen_target:
                        break
                    if cand_num in seen_blocks:
                        continue
                    seen_blocks.add(cand_num)
                    sample = await _extract_block_sample(client, cand_num)
                    if sample is not None:
                        sample["block_kind"] = "xen_heavy"
                        sample["xen_log_count"] = xen_logs
                        xen_pool.append(sample)

            # Fill remaining slots with deterministic pseudo-random blocks across the age window
            rand_target = pool_size - len(xen_pool)
            rng = random.Random(age_days * 10007 + 42)
            lo_win = max(1, base_num - xen_scan_radius)
            hi_win = base_num + xen_scan_radius
            attempts = 0
            max_attempts = max(rand_target * 5, 20)
            while len(random_pool) < rand_target and attempts < max_attempts:
                cand_num = base_num if attempts == 0 else rng.randint(lo_win, hi_win)
                attempts += 1
                if cand_num in seen_blocks:
                    continue
                seen_blocks.add(cand_num)
                cand_blk = base_blk if cand_num == base_num else None
                sample = await _extract_block_sample(client, cand_num, cand_blk)
                if sample is not None:
                    sample["block_kind"] = "random"
                    sample["xen_log_count"] = 0
                    random_pool.append(sample)

            # Interleave XEN-heavy and random blocks so pool[0] is XEN-heavy when available
            pool: list[dict[str, Any]] = []
            for i in range(max(len(xen_pool), len(random_pool))):
                if i < len(xen_pool):
                    pool.append(xen_pool[i])
                if i < len(random_pool):
                    pool.append(random_pool[i])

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
        "schema_version": 2,
        "network": "base-mainnet",
        "chain_id": 8453,
        "generated_at_utc": now_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "generated_at_est": now_est.strftime("%Y-%m-%dT%H:%M:%S-05:00"),
        "anchor_block": anchor_block,
        "anchor_block_hex": hex(anchor_block),
        "anchor_timestamp": anchor_ts,
        "pool_size": pool_size,
        "pool_stride": pool_stride,
        "xen_ratio": xen_ratio,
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
