"""Request parameter builders and workload variants for all 21 Base mainnet read RPCs."""

from __future__ import annotations

from typing import Any

from rpc_perf.config import (
    ALL_METHODS,
    BASE_MULTICALL3_ADDRESS,
    BASE_UNISWAP_V3_QUOTER_V2,
    BASE_USDC_ADDRESS,
    BASE_WETH_ADDRESS,
    BASE_XEN_ADDRESSES,
    ERC20_APPROVAL_TOPIC,
    ERC20_BALANCE_OF_SELECTOR,
    ERC20_DECIMALS_DATA,
    ERC20_SYMBOL_DATA,
    ERC20_TRANSFER_TOPIC,
    MULTICALL3_AGGREGATE3_SELECTOR,
    MULTICALL3_GET_BLOCK_NUMBER_DATA,
    MULTICALL3_GET_ETH_BALANCE_SELECTOR,
    UNISWAP_V3_QUOTE_EXACT_INPUT_SINGLE_SELECTOR,
    XEN_GLOBAL_RANK_DATA,
)

METHOD_VARIANTS: dict[str, tuple[str, ...]] = {
    "eth_feeHistory": ("blocks_5", "blocks_50", "blocks_256", "blocks_1024"),
    "eth_getBlockByHash": ("tx_hashes", "full_txs"),
    "eth_getBlockByNumber": ("tx_hashes", "full_txs"),
    "eth_getBlockReceipts": ("default",),
    "eth_getBlockTransactionCountByHash": ("default",),
    "eth_getBlockTransactionCountByNumber": ("default",),
    "eth_getBalance": ("sender", "alt_sender", "contract"),
    "eth_getStorageAt": ("usdc_impl", "block_contract_slot0", "usdc_slot0"),
    "eth_getTransactionCount": ("sender", "alt_sender", "contract"),
    "eth_getCode": ("usdc_proxy", "block_contract", "multicall3"),
    "eth_call": (
        "usdc_total_supply",
        "usdc_balance_of",
        "multicall3_batch_20",
        "uniswap_v3_quote_10eth",
        "uniswap_v3_quote_500eth",
        "state_override_quote",
    ),
    "eth_simulateV1": ("single_block_1call", "single_block_3calls", "multi_block_3blocks"),
    "eth_getTransactionByHash": ("default_tx", "high_gas_tx", "low_gas_tx"),
    "eth_getTransactionByBlockHashAndIndex": ("default_tx", "high_gas_tx", "low_gas_tx"),
    "eth_getTransactionByBlockNumberAndIndex": ("default_tx", "high_gas_tx", "low_gas_tx"),
    "eth_getTransactionReceipt": ("default_tx", "high_gas_tx", "low_gas_tx"),
    "eth_getLogs": (
        "range_1_addr",
        "range_10_addr",
        "range_25_addr_topic",
        "range_20_usdc_transfer",
        "range_200_usdc_approval",
        "range_5_unfiltered",
    ),
    "eth_getFilterLogs": (
        "range_1_addr",
        "range_10_addr",
        "range_25_addr_topic",
        "range_20_usdc_transfer",
        "range_200_usdc_approval",
        "range_5_unfiltered",
    ),
    "debug_traceTransaction": (
        "callTracer_low_gas",
        "callTracer_high_gas",
        "callTracer_top_only",
        "prestateTracer",
    ),
    "debug_traceBlockByNumber": ("callTracer", "callTracer_top_only", "prestateTracer"),
    "trace_block": ("default",),
}


def get_method_variants(method: str) -> tuple[str, ...]:
    """Return the ordered tuple of deterministic query variants for a method."""
    if method not in METHOD_VARIANTS:
        raise ValueError(f"Unknown RPC method '{method}'. Expected one of: {', '.join(ALL_METHODS)}")
    return METHOD_VARIANTS[method]


def _pad_address(address: str) -> str:
    """Left-pad a 20-byte hex address to 32 bytes (64 hex chars, no 0x prefix)."""
    return address.lower().removeprefix("0x").rjust(64, "0")


def _pad_uint(value: int) -> str:
    """Encode a non-negative integer as a 32-byte big-endian hex word (no 0x prefix)."""
    return f"{value:064x}"


def _encode_balance_of(address: str) -> str:
    """ABI-encode ERC-20 balanceOf(address)."""
    return ERC20_BALANCE_OF_SELECTOR + _pad_address(address)


def _encode_get_eth_balance(address: str) -> str:
    """ABI-encode Multicall3.getEthBalance(address)."""
    return MULTICALL3_GET_ETH_BALANCE_SELECTOR + _pad_address(address)


def _encode_uniswap_v3_quote_single(
    token_in: str,
    token_out: str,
    amount_in: int,
    fee: int,
) -> str:
    """ABI-encode Uniswap V3 QuoterV2.quoteExactInputSingle((address,address,uint256,uint24,uint160))."""
    return (
        UNISWAP_V3_QUOTE_EXACT_INPUT_SINGLE_SELECTOR
        + _pad_address(token_in)
        + _pad_address(token_out)
        + _pad_uint(amount_in)
        + _pad_uint(fee)
        + _pad_uint(0)
    )


def _encode_multicall3_aggregate3(calls: list[tuple[str, bool, str]]) -> str:
    """ABI-encode Multicall3.aggregate3((address target, bool allowFailure, bytes callData)[])."""
    # Top-level single dynamic array parameter: offset = 0x20
    parts: list[str] = [_pad_uint(32), _pad_uint(len(calls))]
    encoded_tuples: list[str] = []
    for target, allow_failure, calldata_hex in calls:
        raw = bytes.fromhex(calldata_hex.removeprefix("0x"))
        padded_len = ((len(raw) + 31) // 32) * 32
        padded_hex = raw.hex().ljust(padded_len * 2, "0")
        # Tuple layout: address (32B) | bool (32B) | offset to bytes (96) | length (32B) | data
        tuple_hex = (
            _pad_address(target)
            + _pad_uint(1 if allow_failure else 0)
            + _pad_uint(96)
            + _pad_uint(len(raw))
            + padded_hex
        )
        encoded_tuples.append(tuple_hex)

    # Offsets for each tuple relative to the start of the array elements
    offset = len(calls) * 32
    for t_hex in encoded_tuples:
        parts.append(_pad_uint(offset))
        offset += len(t_hex) // 2
    parts.extend(encoded_tuples)
    return MULTICALL3_AGGREGATE3_SELECTOR + "".join(parts)


def _build_log_filter(sample: dict[str, Any], variant: str) -> dict[str, Any]:
    """Build an eth_getLogs / eth_getFilterLogs filter for the given range/filter variant."""
    block_num = int(sample["block_number"])
    block_hex = sample["block_number_hex"]
    log_addr = sample["log_address"]
    log_topic0 = sample.get("log_topic0")

    if variant == "range_1_addr":
        return {"fromBlock": block_hex, "toBlock": block_hex, "address": log_addr}
    if variant == "range_10_addr":
        return {"fromBlock": block_hex, "toBlock": hex(block_num + 9), "address": log_addr}
    if variant == "range_25_addr_topic":
        filt: dict[str, Any] = {
            "fromBlock": block_hex,
            "toBlock": hex(block_num + 24),
            "address": log_addr,
        }
        if log_topic0:
            filt["topics"] = [log_topic0]
        return filt
    if variant == "range_20_usdc_transfer":
        return {
            "fromBlock": block_hex,
            "toBlock": hex(block_num + 19),
            "address": BASE_USDC_ADDRESS,
            "topics": [ERC20_TRANSFER_TOPIC],
        }
    if variant == "range_200_usdc_approval":
        return {
            "fromBlock": block_hex,
            "toBlock": hex(block_num + 199),
            "address": BASE_USDC_ADDRESS,
            "topics": [ERC20_APPROVAL_TOPIC],
        }
    if variant == "range_5_unfiltered":
        return {"fromBlock": block_hex, "toBlock": hex(block_num + 4)}
    raise ValueError(f"Unknown log filter variant '{variant}'")


def build_rpc_params(
    method: str,
    sample: dict[str, Any],
    variant: str | None = None,
) -> list[Any]:
    """Build deterministic JSON-RPC params for a method and workload variant."""
    variants = get_method_variants(method)
    selected = variant if variant is not None else variants[0]
    if selected not in variants:
        raise ValueError(f"Unknown variant '{selected}' for {method}. Expected one of: {variants}")

    block_hex = sample["block_number_hex"]
    block_hash = sample["block_hash"]
    block_ts = int(sample["block_timestamp"])
    tx_hash = sample["tx_hash"]
    tx_index_hex = sample["tx_index_hex"]
    tx_high_hash = sample.get("tx_high_gas_hash", tx_hash)
    tx_high_idx = sample.get("tx_high_gas_index_hex", tx_index_hex)
    tx_low_hash = sample.get("tx_low_gas_hash", tx_hash)
    tx_low_idx = sample.get("tx_low_gas_index_hex", tx_index_hex)
    sender = sample["sender_address"]
    alt_sender = sample.get("alt_sender_address", sender)
    contract = sample["contract_address"]
    block_contract = sample.get("block_contract_address", contract)
    storage_slot = sample["storage_slot"]
    call_to = sample["call_to"]
    call_data = sample["call_data"]

    if method == "eth_feeHistory":
        if selected == "blocks_5":
            return ["0x5", block_hex, [25, 50, 75]]
        if selected == "blocks_50":
            return ["0x32", block_hex, [10, 25, 50, 75, 90]]
        if selected == "blocks_256":
            return ["0x100", block_hex, [10, 50, 90]]
        if selected == "blocks_1024":
            return ["0x400", block_hex, []]

    if method == "eth_getBlockByHash":
        return [block_hash, selected == "full_txs"]
    if method == "eth_getBlockByNumber":
        return [block_hex, selected == "full_txs"]
    if method == "eth_getBlockReceipts":
        return [block_hex]
    if method == "eth_getBlockTransactionCountByHash":
        return [block_hash]
    if method == "eth_getBlockTransactionCountByNumber":
        return [block_hex]

    if method == "eth_getBalance":
        addr = {"sender": sender, "alt_sender": alt_sender, "contract": block_contract}[selected]
        return [addr, block_hex]

    if method == "eth_getStorageAt":
        if selected == "usdc_impl":
            return [contract, storage_slot, block_hex]
        if selected == "block_contract_slot0":
            return [block_contract, "0x0", block_hex]
        if selected == "usdc_slot0":
            return [contract, "0x0", block_hex]

    if method == "eth_getTransactionCount":
        addr = {"sender": sender, "alt_sender": alt_sender, "contract": block_contract}[selected]
        return [addr, block_hex]

    if method == "eth_getCode":
        addr = {
            "usdc_proxy": contract,
            "block_contract": block_contract,
            "multicall3": BASE_MULTICALL3_ADDRESS,
        }[selected]
        return [addr, block_hex]

    if method == "eth_call":
        if selected == "usdc_total_supply":
            return [{"to": call_to, "data": call_data}, block_hex]
        if selected == "usdc_balance_of":
            return [{"to": BASE_USDC_ADDRESS, "data": _encode_balance_of(sender)}, block_hex]
        if selected == "multicall3_batch_20":
            xen_token = BASE_XEN_ADDRESSES[0]
            batch_data = _encode_multicall3_aggregate3(
                [
                    (BASE_USDC_ADDRESS, True, call_data),
                    (BASE_USDC_ADDRESS, True, ERC20_DECIMALS_DATA),
                    (BASE_USDC_ADDRESS, True, ERC20_SYMBOL_DATA),
                    (BASE_USDC_ADDRESS, True, _encode_balance_of(sender)),
                    (BASE_USDC_ADDRESS, True, _encode_balance_of(alt_sender)),
                    (BASE_USDC_ADDRESS, True, _encode_balance_of(block_contract)),
                    (BASE_USDC_ADDRESS, True, _encode_balance_of(BASE_WETH_ADDRESS)),
                    (BASE_USDC_ADDRESS, True, _encode_balance_of(BASE_UNISWAP_V3_QUOTER_V2)),
                    (BASE_WETH_ADDRESS, True, call_data),
                    (BASE_WETH_ADDRESS, True, ERC20_SYMBOL_DATA),
                    (BASE_WETH_ADDRESS, True, _encode_balance_of(sender)),
                    (BASE_WETH_ADDRESS, True, _encode_balance_of(alt_sender)),
                    (BASE_WETH_ADDRESS, True, _encode_balance_of(block_contract)),
                    (BASE_WETH_ADDRESS, True, _encode_balance_of(BASE_USDC_ADDRESS)),
                    (xen_token, True, call_data),
                    (xen_token, True, XEN_GLOBAL_RANK_DATA),
                    (xen_token, True, _encode_balance_of(sender)),
                    (BASE_MULTICALL3_ADDRESS, True, _encode_get_eth_balance(sender)),
                    (BASE_MULTICALL3_ADDRESS, True, _encode_get_eth_balance(alt_sender)),
                    (BASE_MULTICALL3_ADDRESS, True, MULTICALL3_GET_BLOCK_NUMBER_DATA),
                ]
            )
            return [{"to": BASE_MULTICALL3_ADDRESS, "data": batch_data}, block_hex]
        if selected == "uniswap_v3_quote_10eth":
            data = _encode_uniswap_v3_quote_single(
                BASE_WETH_ADDRESS, BASE_USDC_ADDRESS, 10 * 10**18, 500
            )
            return [{"to": BASE_UNISWAP_V3_QUOTER_V2, "data": data}, block_hex]
        if selected == "uniswap_v3_quote_500eth":
            data = _encode_uniswap_v3_quote_single(
                BASE_WETH_ADDRESS, BASE_USDC_ADDRESS, 500 * 10**18, 500
            )
            return [{"to": BASE_UNISWAP_V3_QUOTER_V2, "data": data}, block_hex]
        if selected == "state_override_quote":
            data = _encode_uniswap_v3_quote_single(
                BASE_WETH_ADDRESS, BASE_USDC_ADDRESS, 10 * 10**18, 500
            )
            return [
                {"from": sender, "to": BASE_UNISWAP_V3_QUOTER_V2, "data": data},
                block_hex,
                {sender: {"balance": hex(1000 * 10**18)}},
            ]

    if method == "eth_simulateV1":
        # Pin blockOverrides.time so Base 2s block-time defaults match across clients
        if selected == "single_block_1call":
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
        if selected == "single_block_3calls":
            return [
                {
                    "blockStateCalls": [
                        {
                            "blockOverrides": {"time": hex(block_ts + 2)},
                            "calls": [
                                {"to": call_to, "data": call_data},
                                {"to": BASE_USDC_ADDRESS, "data": _encode_balance_of(sender)},
                                {"to": BASE_USDC_ADDRESS, "data": ERC20_DECIMALS_DATA},
                            ],
                        }
                    ],
                    "validation": False,
                },
                block_hex,
            ]
        if selected == "multi_block_3blocks":
            return [
                {
                    "blockStateCalls": [
                        {
                            "blockOverrides": {"time": hex(block_ts + 2)},
                            "calls": [{"to": call_to, "data": call_data}],
                        },
                        {
                            "blockOverrides": {"time": hex(block_ts + 4)},
                            "calls": [{"to": BASE_USDC_ADDRESS, "data": _encode_balance_of(sender)}],
                        },
                        {
                            "blockOverrides": {"time": hex(block_ts + 6)},
                            "calls": [{"to": BASE_USDC_ADDRESS, "data": ERC20_SYMBOL_DATA}],
                        },
                    ],
                    "validation": False,
                },
                block_hex,
            ]

    if method == "eth_getTransactionByHash":
        h = {"default_tx": tx_hash, "high_gas_tx": tx_high_hash, "low_gas_tx": tx_low_hash}[selected]
        return [h]
    if method == "eth_getTransactionByBlockHashAndIndex":
        idx = {"default_tx": tx_index_hex, "high_gas_tx": tx_high_idx, "low_gas_tx": tx_low_idx}[selected]
        return [block_hash, idx]
    if method == "eth_getTransactionByBlockNumberAndIndex":
        idx = {"default_tx": tx_index_hex, "high_gas_tx": tx_high_idx, "low_gas_tx": tx_low_idx}[selected]
        return [block_hex, idx]
    if method == "eth_getTransactionReceipt":
        h = {"default_tx": tx_hash, "high_gas_tx": tx_high_hash, "low_gas_tx": tx_low_hash}[selected]
        return [h]

    if method in ("eth_getLogs", "eth_getFilterLogs"):
        # eth_getFilterLogs is special-cased in runner/client via eth_newFilter -> eth_getFilterLogs -> eth_uninstallFilter
        return [_build_log_filter(sample, selected)]

    if method == "debug_traceTransaction":
        if selected == "callTracer_low_gas":
            return [tx_low_hash, {"tracer": "callTracer"}]
        if selected == "callTracer_high_gas":
            return [tx_high_hash, {"tracer": "callTracer"}]
        if selected == "callTracer_top_only":
            return [tx_high_hash, {"tracer": "callTracer", "tracerConfig": {"onlyTopCall": True}}]
        if selected == "prestateTracer":
            return [tx_hash, {"tracer": "prestateTracer"}]

    if method == "debug_traceBlockByNumber":
        if selected == "callTracer":
            return [block_hex, {"tracer": "callTracer"}]
        if selected == "callTracer_top_only":
            return [block_hex, {"tracer": "callTracer", "tracerConfig": {"onlyTopCall": True}}]
        if selected == "prestateTracer":
            return [block_hex, {"tracer": "prestateTracer"}]

    if method == "trace_block":
        return [block_hex]

    raise ValueError(f"Unhandled method/variant: {method}/{selected}")
