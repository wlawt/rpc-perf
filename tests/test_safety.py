"""Tests for URL/secret redaction safety and full 21-method request generation."""

from __future__ import annotations

from rpc_perf.config import ALL_METHODS, scrub_sensitive_text
from rpc_perf.methods import build_rpc_params


def test_scrub_sensitive_text_redacts_urls_and_secrets() -> None:
    """Verify URLs and explicit forbidden tokens are always redacted."""
    secret_url = "https://internal-rpc.example.internal/v1/secret-key"
    raw = f"Connection failed to {secret_url} (upstream https://other.example/x)"
    cleaned = scrub_sensitive_text(raw, forbidden=(secret_url,))
    assert "internal-rpc" not in cleaned, "secret host must be stripped"
    assert "secret-key" not in cleaned, "secret path must be stripped"
    assert "other.example" not in cleaned, "any embedded URL must be stripped"
    assert cleaned.count("<REDACTED_URL>") == 2, "both URLs must be replaced with <REDACTED_URL>"


def test_all_21_methods_build_valid_params() -> None:
    """Verify every one of the 21 Base read RPCs builds non-empty params from a fixture."""
    assert len(ALL_METHODS) == 21, f"expected exactly 21 RPC methods, got {len(ALL_METHODS)}"
    sample = {
        "block_number": 66045045,
        "block_number_hex": "0x3efc475",
        "block_hash": "0x" + "11" * 32,
        "block_timestamp": 1796399384,
        "tx_count": 32,
        "tx_hash": "0x" + "22" * 32,
        "tx_index_hex": "0x1",
        "sender_address": "0x" + "33" * 20,
        "contract_address": "0x833589fcd6edb6e08f4c7c32d4f71b54bda02913",
        "storage_slot": "0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc",
        "call_to": "0x833589fcd6edb6e08f4c7c32d4f71b54bda02913",
        "call_data": "0x18160ddd",
        "log_address": "0x" + "44" * 20,
    }
    for method in ALL_METHODS:
        params = build_rpc_params(method, sample)
        assert isinstance(params, list) and len(params) >= 1, (
            f"method {method} must return a non-empty list of JSON-RPC params"
        )
