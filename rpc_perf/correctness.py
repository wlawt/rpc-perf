"""Canonical JSON normalization, hashing, payload storage, and diffing for RPC correctness."""

from __future__ import annotations

import gzip
import hashlib
import json
import re
from pathlib import Path
from typing import Any

_HEX_RE = re.compile(r"^0x[0-9a-fA-F]+$")

# Optional fields that Geth vs Reth may omit vs emit as null without semantic difference
_OPTIONAL_NULLABLE_FIELDS: frozenset[str] = frozenset(
    {
        "accessList",
        "authorizationList",
        "blobVersionedHashes",
        "maxFeePerBlobGas",
        "yParity",
        "depositReceiptVersion",
        "depositNonce",
        "mint",
        "sourceHash",
        "isSystemTx",
        "withdrawalsRoot",
        "blobGasUsed",
        "excessBlobGas",
        "parentBeaconBlockRoot",
        "requestsHash",
        "revertReason",
    }
)


def normalize_rpc_value(method: str, value: Any) -> Any:
    """Return a canonical representation of a JSON-RPC result for deterministic comparison.

    - Lowercases hex strings (preserving exact byte length / leading zeros).
    - Drops keys whose value is None when they are known optional cross-client fields.
    - For eth_simulateV1, strips client-specific simulated block hash (depends on extraData/randao).
    """
    if isinstance(value, str):
        return value.lower() if _HEX_RE.match(value) else value
    if isinstance(value, list):
        return [normalize_rpc_value(method, item) for item in value]
    if isinstance(value, dict):
        out: dict[str, Any] = {}
        for key in sorted(value.keys()):
            val = value[key]
            if val is None and key in _OPTIONAL_NULLABLE_FIELDS:
                continue
            if method == "eth_simulateV1" and key in ("hash", "stateRoot", "transactionsRoot"):
                continue
            out[key] = normalize_rpc_value(method, val)
        return out
    return value


def canonical_json_bytes(value: Any) -> bytes:
    """Serialize normalized JSON deterministically to UTF-8 bytes."""
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode(
        "utf-8"
    )


def canonical_sha256(method: str, value: Any) -> tuple[str, int]:
    """Return (sha256_hex, byte_length) of the canonicalized RPC result."""
    normalized = normalize_rpc_value(method, value)
    raw = canonical_json_bytes(normalized)
    return hashlib.sha256(raw).hexdigest(), len(raw)


def save_gzipped_payload(path: Path, normalized_value: Any) -> None:
    """Write canonical JSON to a deterministic gzip file (mtime=0 for clean git diffs)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = canonical_json_bytes(normalized_value)
    with path.open("wb") as fh:
        with gzip.GzipFile(filename="", mode="wb", fileobj=fh, mtime=0) as gz:
            gz.write(raw)


def load_gzipped_payload(path: Path) -> Any:
    """Load canonical JSON from a gzipped payload file."""
    with gzip.open(path, "rb") as gz:
        return json.loads(gz.read().decode("utf-8"))


def diff_json(expected: Any, actual: Any, path: str = "$", max_diffs: int = 20) -> list[dict[str, Any]]:
    """Return up to max_diffs structured differences between two canonical JSON values."""
    diffs: list[dict[str, Any]] = []

    def _walk(exp: Any, act: Any, cur_path: str) -> None:
        if len(diffs) >= max_diffs:
            return
        if type(exp) is not type(act):
            diffs.append(
                {
                    "path": cur_path,
                    "kind": "type_mismatch",
                    "expected": _truncate(exp),
                    "actual": _truncate(act),
                }
            )
            return
        if isinstance(exp, dict):
            exp_keys = set(exp.keys())
            act_keys = set(act.keys())
            for k in sorted(exp_keys - act_keys):
                if len(diffs) >= max_diffs:
                    return
                diffs.append({"path": f"{cur_path}.{k}", "kind": "missing_key", "expected": _truncate(exp[k])})
            for k in sorted(act_keys - exp_keys):
                if len(diffs) >= max_diffs:
                    return
                diffs.append({"path": f"{cur_path}.{k}", "kind": "extra_key", "actual": _truncate(act[k])})
            for k in sorted(exp_keys & act_keys):
                _walk(exp[k], act[k], f"{cur_path}.{k}")
            return
        if isinstance(exp, list):
            if len(exp) != len(act):
                diffs.append(
                    {
                        "path": cur_path,
                        "kind": "length_mismatch",
                        "expected_len": len(exp),
                        "actual_len": len(act),
                    }
                )
            for i in range(min(len(exp), len(act))):
                if len(diffs) >= max_diffs:
                    return
                _walk(exp[i], act[i], f"{cur_path}[{i}]")
            return
        if exp != act:
            diffs.append(
                {
                    "path": cur_path,
                    "kind": "value_mismatch",
                    "expected": _truncate(exp),
                    "actual": _truncate(act),
                }
            )

    _walk(expected, actual, path)
    return diffs


def validate_trace_block_schema(value: Any) -> tuple[bool, str]:
    """Structural sanity check for trace_block when reference does not support it (-32601)."""
    if not isinstance(value, list):
        return False, f"expected list of trace objects, got {type(value).__name__}"
    if not value:
        return True, "empty trace list"
    first = value[0]
    if not isinstance(first, dict):
        return False, f"expected dict trace element, got {type(first).__name__}"
    required = {"action", "type"}
    missing = required - set(first.keys())
    if missing:
        return False, f"trace entry missing required keys: {sorted(missing)}"
    return True, f"valid schema ({len(value)} traces)"


def _truncate(value: Any, limit: int = 160) -> Any:
    text = json.dumps(value, sort_keys=True) if isinstance(value, (dict, list)) else repr(value)
    if len(text) <= limit:
        return value
    return text[:limit] + "...(truncated)"
