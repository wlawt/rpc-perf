"""Generate runnable curl and cast scripts from pinned fixtures/base_mainnet.json."""

from __future__ import annotations

import json
import shlex
import stat
from pathlib import Path
from typing import Any

from rpc_perf.config import ALL_METHODS, DEFAULT_FIXTURES_PATH, DEFAULT_SCRIPTS_DIR
from rpc_perf.discover import load_fixtures
from rpc_perf.methods import build_rpc_params, get_method_variants

_ENV_RESOLVER_HEADER = """#!/usr/bin/env bash
# Auto-generated from fixtures/base_mainnet.json. Do not hardcode RPC URLs here.
# Usage:
#   ./scripts/{script_name} [candidate|reference] [method_filter] [age_filter] [variant_filter]
# Example:
#   ./scripts/{script_name} candidate eth_getLogs 30d range_200_usdc_approval
set -euo pipefail

TARGET="${{1:-candidate}}"
METHOD_FILTER="${{2:-}}"
AGE_FILTER="${{3:-}}"
VARIANT_FILTER="${{4:-}}"

SCRIPT_DIR="$(cd "$(dirname "${{BASH_SOURCE[0]}}")" && pwd)"
ENV_FILE="${{SCRIPT_DIR}}/../.env"
if [[ -f "${{ENV_FILE}}" ]]; then
  while IFS='=' read -r k v; do
    [[ -z "${{k}}" || "${{k}}" =~ ^[[:space:]]*# ]] && continue
    v="${{v%$'\\r'}}"
    v="${{v#\\"}}"; v="${{v%\\"}}"
    v="${{v#\\'}}"; v="${{v%\\'}}"
    export "${{k}}=${{v}}"
  done < "${{ENV_FILE}}"
fi

if [[ -n "${{RPC_URL:-}}" ]]; then
  ENDPOINT="${{RPC_URL}}"
elif [[ "${{TARGET}}" == "reference" ]]; then
  ENDPOINT="${{REFERENCE:?Set REFERENCE in .env}}"
elif [[ "${{TARGET}}" == "candidate" ]]; then
  ENDPOINT="${{CANDIDATE:?Set CANDIDATE in .env}}"
else
  echo "Usage: $0 [candidate|reference] [method_filter] [age_filter] [variant_filter]" >&2
  exit 1
fi

should_run() {{
  local method="$1"
  local age="$2"
  local variant="$3"
  [[ -n "${{METHOD_FILTER}}" && "${{METHOD_FILTER}}" != "${{method}}" ]] && return 1
  [[ -n "${{AGE_FILTER}}" && "${{AGE_FILTER}}" != "${{age}}" ]] && return 1
  [[ -n "${{VARIANT_FILTER}}" && "${{VARIANT_FILTER}}" != "${{variant}}" ]] && return 1
  return 0
}}
"""


def export_scripts(
    fixtures_path: Path = DEFAULT_FIXTURES_PATH,
    scripts_dir: Path = DEFAULT_SCRIPTS_DIR,
) -> tuple[Path, Path]:
    """Generate scripts/curl_examples.sh and scripts/cast_examples.sh."""
    fixtures, _ = load_fixtures(fixtures_path)
    scripts_dir.mkdir(parents=True, exist_ok=True)

    curl_path = scripts_dir / "curl_examples.sh"
    cast_path = scripts_dir / "cast_examples.sh"

    curl_lines = [_ENV_RESOLVER_HEADER.format(script_name="curl_examples.sh")]
    curl_lines.append(
        """run_curl() {
  local method="$1"
  local age="$2"
  local variant="$3"
  local payload="$4"
  should_run "${method}" "${age}" "${variant}" || return 0
  echo "=== ${method} (${age} / ${variant}) ==="
  curl -sS --max-time 60 -X POST "${ENDPOINT}" \\
    -H 'Content-Type: application/json' \\
    -d "${payload}" | head -c 300
  echo ""
}

run_curl_filter_logs() {
  local age="$1"
  local variant="$2"
  local filter_payload="$3"
  should_run "eth_getFilterLogs" "${age}" "${variant}" || return 0
  echo "=== eth_getFilterLogs (${age} / ${variant}) ==="
  local fid
  fid="$(curl -sS --max-time 60 -X POST "${ENDPOINT}" \\
    -H 'Content-Type: application/json' \\
    -d "${filter_payload}" | jq -r '.result // empty')"
  if [[ -z "${fid}" ]]; then
    echo "eth_newFilter failed"
    return 0
  fi
  curl -sS --max-time 60 -X POST "${ENDPOINT}" \\
    -H 'Content-Type: application/json' \\
    -d "{\\"jsonrpc\\":\\"2.0\\",\\"id\\":2,\\"method\\":\\"eth_getFilterLogs\\",\\"params\\":[\\"${fid}\\"]}" | head -c 300
  echo ""
  curl -sS --max-time 60 -X POST "${ENDPOINT}" \\
    -H 'Content-Type: application/json' \\
    -d "{\\"jsonrpc\\":\\"2.0\\",\\"id\\":3,\\"method\\":\\"eth_uninstallFilter\\",\\"params\\":[\\"${fid}\\"]}" >/dev/null || true
}
"""
    )

    cast_lines = [_ENV_RESOLVER_HEADER.format(script_name="cast_examples.sh")]
    cast_lines.append(
        """run_cast() {
  local method="$1"
  local age="$2"
  local variant="$3"
  shift 3
  should_run "${method}" "${age}" "${variant}" || return 0
  echo "=== ${method} (${age} / ${variant}) ==="
  cast rpc --rpc-url "${ENDPOINT}" "${method}" "$@" | head -c 300
  echo ""
}

run_cast_filter_logs() {
  local age="$1"
  local variant="$2"
  local filter_json="$3"
  should_run "eth_getFilterLogs" "${age}" "${variant}" || return 0
  echo "=== eth_getFilterLogs (${age} / ${variant}) ==="
  local fid
  fid="$(cast rpc --rpc-url "${ENDPOINT}" eth_newFilter "${filter_json}" | tr -d '"')"
  if [[ -z "${fid}" ]]; then
    echo "eth_newFilter failed"
    return 0
  fi
  cast rpc --rpc-url "${ENDPOINT}" eth_getFilterLogs "${fid}" | head -c 300
  echo ""
  cast rpc --rpc-url "${ENDPOINT}" eth_uninstallFilter "${fid}" >/dev/null || true
}
"""
    )

    for method in ALL_METHODS:
        curl_lines.append(f"\n# --- {method} ---")
        cast_lines.append(f"\n# --- {method} ---")
        variants = get_method_variants(method)
        for age_key, age_data in fixtures["ages"].items():
            sample: dict[str, Any] = age_data["pool"][0]
            for variant in variants:
                params = build_rpc_params(method, sample, variant=variant)
                if method == "eth_getFilterLogs":
                    filter_payload = json.dumps(
                        {"jsonrpc": "2.0", "id": 1, "method": "eth_newFilter", "params": params},
                        separators=(",", ":"),
                    )
                    curl_lines.append(
                        f"run_curl_filter_logs {shlex.quote(age_key)} {shlex.quote(variant)} {shlex.quote(filter_payload)}"
                    )
                    cast_lines.append(
                        f"run_cast_filter_logs {shlex.quote(age_key)} {shlex.quote(variant)} {shlex.quote(json.dumps(params[0], separators=(',', ':')))}"
                    )
                else:
                    payload = json.dumps(
                        {"jsonrpc": "2.0", "id": 1, "method": method, "params": params},
                        separators=(",", ":"),
                    )
                    curl_lines.append(
                        f"run_curl {shlex.quote(method)} {shlex.quote(age_key)} {shlex.quote(variant)} {shlex.quote(payload)}"
                    )
                    cast_args = " ".join(_format_cast_arg(p) for p in params)
                    cast_lines.append(
                        f"run_cast {shlex.quote(method)} {shlex.quote(age_key)} {shlex.quote(variant)} {cast_args}"
                    )

    curl_path.write_text("\n".join(curl_lines) + "\n", encoding="utf-8")
    cast_path.write_text("\n".join(cast_lines) + "\n", encoding="utf-8")
    for p in (curl_path, cast_path):
        p.chmod(p.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)

    return curl_path, cast_path


def _format_cast_arg(param: Any) -> str:
    if isinstance(param, bool):
        return "true" if param else "false"
    if isinstance(param, str):
        return shlex.quote(param)
    return shlex.quote(json.dumps(param, separators=(",", ":")))
