"""Unit tests for RPC workload variants and parameter builders."""

from __future__ import annotations

from rpc_perf.config import ALL_METHODS, BASE_MULTICALL3_ADDRESS, BASE_USDC_ADDRESS
from rpc_perf.methods import build_rpc_params, get_method_variants


def _sample() -> dict:
    return {
        "block_number": 50000000,
        "block_number_hex": hex(50000000),
        "block_hash": "0x" + "ab" * 32,
        "block_timestamp": 1750000000,
        "tx_count": 42,
        "tx_hash": "0x" + "11" * 32,
        "tx_index_hex": "0x1",
        "tx_high_gas_hash": "0x" + "22" * 32,
        "tx_high_gas_index_hex": "0x5",
        "tx_low_gas_hash": "0x" + "33" * 32,
        "tx_low_gas_index_hex": "0x2",
        "sender_address": "0x" + "aa" * 20,
        "alt_sender_address": "0x" + "bb" * 20,
        "contract_address": BASE_USDC_ADDRESS,
        "block_contract_address": "0x" + "cc" * 20,
        "storage_slot": "0x" + "00" * 31 + "01",
        "call_to": BASE_USDC_ADDRESS,
        "call_data": "0x18160ddd",
        "log_address": "0x" + "dd" * 20,
        "log_topic0": "0x" + "ee" * 32,
    }


def test_all_methods_have_valid_variants() -> None:
    """Every method in ALL_METHODS builds valid JSON-RPC params for every declared variant."""
    s = _sample()
    for method in ALL_METHODS:
        variants = get_method_variants(method)
        assert len(variants) >= 1, f"{method} must define at least 1 variant"
        for variant in variants:
            params = build_rpc_params(method, s, variant=variant)
            assert isinstance(params, list), f"{method}/{variant} must return a list"
            assert len(params) >= 1, f"{method}/{variant} params must be non-empty"


def test_eth_get_logs_ranges_vary() -> None:
    """eth_getLogs variants cover 1, 5, 10, 20, 25, and 200-block ranges with distinct filters."""
    s = _sample()
    spans = {}
    for variant in get_method_variants("eth_getLogs"):
        filt = build_rpc_params("eth_getLogs", s, variant=variant)[0]
        span = int(filt["toBlock"], 16) - int(filt["fromBlock"], 16) + 1
        spans[variant] = span
    assert spans["range_1_addr"] == 1, "range_1_addr should span 1 block"
    assert spans["range_5_unfiltered"] == 5, "range_5_unfiltered should span 5 blocks"
    assert spans["range_10_addr"] == 10, "range_10_addr should span 10 blocks"
    assert spans["range_20_usdc_transfer"] == 20, "range_20_usdc_transfer should span 20 blocks"
    assert spans["range_25_addr_topic"] == 25, "range_25_addr_topic should span 25 blocks"
    assert spans["range_200_usdc_approval"] == 200, "range_200_usdc_approval should span 200 blocks"


def test_eth_call_multicall3_and_balance_of() -> None:
    """eth_call variants target USDC reads and Multicall3 aggregate3 batch."""
    s = _sample()
    bal = build_rpc_params("eth_call", s, variant="usdc_balance_of")
    assert bal[0]["to"] == BASE_USDC_ADDRESS, "usdc_balance_of must target Base USDC"
    assert bal[0]["data"].startswith("0x70a08231"), "usdc_balance_of must use balanceOf selector"
    assert len(bal[0]["data"]) == 2 + 8 + 64, "balanceOf calldata must be 36 bytes"

    mc = build_rpc_params("eth_call", s, variant="multicall3_batch_20")
    assert mc[0]["to"] == BASE_MULTICALL3_ADDRESS, "multicall3_batch_20 must target Multicall3"
    assert mc[0]["data"].startswith("0x82ad56cb"), "multicall3_batch_20 must use aggregate3 selector"
    assert len(bytes.fromhex(mc[0]["data"][2:])) > 1500, "multicall3_batch_20 should encode 20 calls"

    q10 = build_rpc_params("eth_call", s, variant="uniswap_v3_quote_10eth")
    q500 = build_rpc_params("eth_call", s, variant="uniswap_v3_quote_500eth")
    so = build_rpc_params("eth_call", s, variant="state_override_quote")
    assert q10[0]["data"].startswith("0xc6a5026a"), "uniswap_v3_quote_10eth must use quoteExactInputSingle"
    assert q500[0]["data"] != q10[0]["data"], "500 ETH quote calldata must differ from 10 ETH"
    assert len(so) == 3 and isinstance(so[2], dict), "state_override_quote must include stateOverride map"


def test_debug_trace_variants_use_distinct_txs_and_tracers() -> None:
    """debug_traceTransaction varies low/high gas txs and callTracer/prestateTracer."""
    s = _sample()
    low = build_rpc_params("debug_traceTransaction", s, variant="callTracer_low_gas")
    high = build_rpc_params("debug_traceTransaction", s, variant="callTracer_high_gas")
    top = build_rpc_params("debug_traceTransaction", s, variant="callTracer_top_only")
    pre = build_rpc_params("debug_traceTransaction", s, variant="prestateTracer")

    assert low[0] == s["tx_low_gas_hash"], "callTracer_low_gas must trace low-gas tx"
    assert high[0] == s["tx_high_gas_hash"], "callTracer_high_gas must trace high-gas tx"
    assert top[1]["tracerConfig"] == {"onlyTopCall": True}, "callTracer_top_only must set onlyTopCall"
    assert pre[1]["tracer"] == "prestateTracer", "prestateTracer must use prestateTracer"
