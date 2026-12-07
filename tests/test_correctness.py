"""Tests for canonical JSON normalization, SHA-256 hashing, and structured diffing."""

from __future__ import annotations

from rpc_perf.correctness import (
    canonical_sha256,
    diff_json,
    normalize_rpc_value,
    validate_trace_block_schema,
)


def test_normalize_preserves_32byte_hex_and_lowercases() -> None:
    """Verify hex strings are lowercased without stripping leading zeros."""
    word = "0x00000000000000000000000000000000000000000000000000000000000000AB"
    normalized = normalize_rpc_value("eth_getStorageAt", word)
    assert normalized == word.lower(), "hex normalization must preserve full 32-byte width and lowercase"
    assert len(normalized) == 66, "32-byte hex string must remain 66 characters"


def test_normalize_drops_optional_null_fields_only() -> None:
    """Verify known optional null fields are omitted while required nulls are kept."""
    tx_geth = {"hash": "0xABCD", "to": None, "yParity": None, "accessList": None}
    tx_reth = {"hash": "0xabcd", "to": None}
    h1, _ = canonical_sha256("eth_getTransactionByHash", tx_geth)
    h2, _ = canonical_sha256("eth_getTransactionByHash", tx_reth)
    assert h1 == h2, "geth and reth tx payloads differing only in optional null fields must hash identically"


def test_normalize_simulate_v1_strips_dynamic_hashes() -> None:
    """Verify eth_simulateV1 strips client-specific simulated block hashes."""
    r1 = [{"hash": "0x1111", "number": "0x10", "calls": [{"returnData": "0x01"}]}]
    r2 = [{"hash": "0x2222", "number": "0x10", "calls": [{"returnData": "0x01"}]}]
    h1, _ = canonical_sha256("eth_simulateV1", r1)
    h2, _ = canonical_sha256("eth_simulateV1", r2)
    assert h1 == h2, "eth_simulateV1 normalization must ignore simulated block hash differences"


def test_diff_json_reports_exact_mismatches() -> None:
    """Verify diff_json reports missing keys, extra keys, and value mismatches."""
    expected = {"a": 1, "b": [10, 20], "only_expected": "x"}
    actual = {"a": 2, "b": [10, 21], "only_actual": "y"}
    diffs = diff_json(expected, actual)
    kinds = {(d["path"], d["kind"]) for d in diffs}
    assert ("$.only_expected", "missing_key") in kinds, "must detect missing_key"
    assert ("$.only_actual", "extra_key") in kinds, "must detect extra_key"
    assert ("$.a", "value_mismatch") in kinds, "must detect value_mismatch on $.a"
    assert ("$.b[1]", "value_mismatch") in kinds, "must detect value_mismatch on $.b[1]"
    assert len(diffs) == 4, f"expected exactly 4 diffs, got {len(diffs)}"


def test_validate_trace_block_schema() -> None:
    """Verify structural schema validation for trace_block responses."""
    ok, _ = validate_trace_block_schema([{"action": {}, "type": "call"}])
    assert ok is True, "valid trace list must pass schema validation"
    ok_bad, _ = validate_trace_block_schema({"not": "a list"})
    assert ok_bad is False, "non-list trace_block response must fail schema validation"
    ok_missing, _ = validate_trace_block_schema([{"foo": "bar"}])
    assert ok_missing is False, "trace entry missing action/type must fail schema validation"
