"""Request parameter builders for all 21 Base mainnet read RPCs."""

from __future__ import annotations

from typing import Any

from rpc_perf.config import ALL_METHODS


def build_rpc_params(method: str, sample: dict[str, Any]) -> list[Any]:
    """Build deterministic JSON-RPC params for a method from a pinned block fixture."""
    block_hex = sample["block_number_hex"]
    block_hash = sample["block_hash"]
    block_ts = int(sample["block_timestamp"])
    tx_hash = sample["tx_hash"]
    tx_index_hex = sample["tx_index_hex"]
    sender = sample["sender_address"]
    contract = sample["contract_address"]
    storage_slot = sample["storage_slot"]
    call_to = sample["call_to"]
    call_data = sample["call_data"]
    log_filter = {
        "fromBlock": block_hex,
        "toBlock": block_hex,
        "address": sample["log_address"],
    }

    if method == "eth_feeHistory":
        return ["0x5", block_hex, [25, 50, 75]]
    if method == "eth_getBlockByHash":
        return [block_hash, False]
    if method == "eth_getBlockByNumber":
        return [block_hex, False]
    if method == "eth_getBlockReceipts":
        return [block_hex]
    if method == "eth_getBlockTransactionCountByHash":
        return [block_hash]
    if method == "eth_getBlockTransactionCountByNumber":
        return [block_hex]
    if method == "eth_getBalance":
        return [sender, block_hex]
    if method == "eth_getStorageAt":
        return [contract, storage_slot, block_hex]
    if method == "eth_getTransactionCount":
        return [sender, block_hex]
    if method == "eth_getCode":
        return [contract, block_hex]
    if method == "eth_call":
        return [{"to": call_to, "data": call_data}, block_hex]
    if method == "eth_simulateV1":
        # Pin blockOverrides.time so Base 2s block-time defaults match across clients
        return [
            {
                "blockStateCalls": [
                    {
                        "blockOverrides": {"time": hex(block_ts + 2)},
                        "calls": [{"to": call_to, "data": call_data}],
                    }
                ],
                "validation": False,
            },
            block_hex,
        ]
    if method == "eth_getTransactionByHash":
        return [tx_hash]
    if method == "eth_getTransactionByBlockHashAndIndex":
        return [block_hash, tx_index_hex]
    if method == "eth_getTransactionByBlockNumberAndIndex":
        return [block_hex, tx_index_hex]
    if method == "eth_getTransactionReceipt":
        return [tx_hash]
    if method == "eth_getLogs":
        return [log_filter]
    if method == "eth_getFilterLogs":
        # Special-cased in runner/client via eth_newFilter -> eth_getFilterLogs -> eth_uninstallFilter
        return [log_filter]
    if method == "debug_traceTransaction":
        return [tx_hash, {"tracer": "callTracer"}]
    if method == "debug_traceBlockByNumber":
        return [block_hex, {"tracer": "callTracer"}]
    if method == "trace_block":
        return [block_hex]

    raise ValueError(f"Unknown RPC method '{method}'. Expected one of: {', '.join(ALL_METHODS)}")
