#!/usr/bin/env bash
# Auto-generated from fixtures/base_mainnet.json. Do not hardcode RPC URLs here.
# Usage:
#   ./scripts/cast_examples.sh [candidate|reference] [method_filter] [age_filter]
# Example:
#   ./scripts/cast_examples.sh candidate eth_call 90d
set -euo pipefail

TARGET="${1:-candidate}"
METHOD_FILTER="${2:-}"
AGE_FILTER="${3:-}"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ENV_FILE="${SCRIPT_DIR}/../.env"
if [[ -f "${ENV_FILE}" ]]; then
  while IFS='=' read -r k v; do
    [[ -z "${k}" || "${k}" =~ ^[[:space:]]*# ]] && continue
    v="${v%$'\r'}"
    v="${v#\"}"; v="${v%\"}"
    v="${v#\'}"; v="${v%\'}"
    export "${k}=${v}"
  done < "${ENV_FILE}"
fi

if [[ -n "${RPC_URL:-}" ]]; then
  ENDPOINT="${RPC_URL}"
elif [[ "${TARGET}" == "reference" ]]; then
  ENDPOINT="${REFERENCE:?Set REFERENCE in .env}"
elif [[ "${TARGET}" == "candidate" ]]; then
  ENDPOINT="${CANDIDATE:?Set CANDIDATE in .env}"
else
  echo "Usage: $0 [candidate|reference] [method_filter] [age_filter]" >&2
  exit 1
fi

should_run() {
  local method="$1"
  local age="$2"
  [[ -n "${METHOD_FILTER}" && "${METHOD_FILTER}" != "${method}" ]] && return 1
  [[ -n "${AGE_FILTER}" && "${AGE_FILTER}" != "${age}" ]] && return 1
  return 0
}

run_cast() {
  local method="$1"
  local age="$2"
  shift 2
  should_run "${method}" "${age}" || return 0
  echo "=== ${method} (${age}) ==="
  cast rpc --rpc-url "${ENDPOINT}" "${method}" "$@" | head -c 300
  echo ""
}

run_cast_filter_logs() {
  local age="$1"
  local filter_json="$2"
  should_run "eth_getFilterLogs" "${age}" || return 0
  echo "=== eth_getFilterLogs (${age}) ==="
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


# --- eth_feeHistory ---
run_cast eth_feeHistory 30d 0x5 0x33109f5 '[25,50,75]'
run_cast eth_feeHistory 90d 0x5 0x3097cf6 '[25,50,75]'
run_cast eth_feeHistory 180d 0x5 0x2ce2972 '[25,50,75]'
run_cast eth_feeHistory 400d 0x5 0x23d2478 '[25,50,75]'

# --- eth_getBlockByHash ---
run_cast eth_getBlockByHash 30d 0x888f65737cfb5e02d35bd00f20b5ec3259d5eb75248e1d94dd59434d16ae6585 false
run_cast eth_getBlockByHash 90d 0x208e6107fba9edad73fec588850d9a437c5861fc495ec76f3ff0df24c2274fa8 false
run_cast eth_getBlockByHash 180d 0xc049d551740108c20a845b1c3c813e3190f9d88dc895e3140cdb66b04dafa99e false
run_cast eth_getBlockByHash 400d 0xbd273fa2f13b78c1a434d7c8265217e5f8bf1607d8e9892e2841a40462739861 false

# --- eth_getBlockByNumber ---
run_cast eth_getBlockByNumber 30d 0x33109f5 false
run_cast eth_getBlockByNumber 90d 0x3097cf6 false
run_cast eth_getBlockByNumber 180d 0x2ce2972 false
run_cast eth_getBlockByNumber 400d 0x23d2478 false

# --- eth_getBlockReceipts ---
run_cast eth_getBlockReceipts 30d 0x33109f5
run_cast eth_getBlockReceipts 90d 0x3097cf6
run_cast eth_getBlockReceipts 180d 0x2ce2972
run_cast eth_getBlockReceipts 400d 0x23d2478

# --- eth_getBlockTransactionCountByHash ---
run_cast eth_getBlockTransactionCountByHash 30d 0x888f65737cfb5e02d35bd00f20b5ec3259d5eb75248e1d94dd59434d16ae6585
run_cast eth_getBlockTransactionCountByHash 90d 0x208e6107fba9edad73fec588850d9a437c5861fc495ec76f3ff0df24c2274fa8
run_cast eth_getBlockTransactionCountByHash 180d 0xc049d551740108c20a845b1c3c813e3190f9d88dc895e3140cdb66b04dafa99e
run_cast eth_getBlockTransactionCountByHash 400d 0xbd273fa2f13b78c1a434d7c8265217e5f8bf1607d8e9892e2841a40462739861

# --- eth_getBlockTransactionCountByNumber ---
run_cast eth_getBlockTransactionCountByNumber 30d 0x33109f5
run_cast eth_getBlockTransactionCountByNumber 90d 0x3097cf6
run_cast eth_getBlockTransactionCountByNumber 180d 0x2ce2972
run_cast eth_getBlockTransactionCountByNumber 400d 0x23d2478

# --- eth_getBalance ---
run_cast eth_getBalance 30d 0x7e05016d568d384b27c9198f536820905e38a4e9 0x33109f5
run_cast eth_getBalance 90d 0xd13da05b9288ba4961973110594bd0fe3428791f 0x3097cf6
run_cast eth_getBalance 180d 0x38c5b44829beacf7eaa608f7f7bc833603394aae 0x2ce2972
run_cast eth_getBalance 400d 0x3f6976003383513f0c5b6f2022ededbbe77e4d38 0x23d2478

# --- eth_getStorageAt ---
run_cast eth_getStorageAt 30d 0x833589fcd6edb6e08f4c7c32d4f71b54bda02913 0x7050c9e0f4ca769c69bd3a8ef740bc37934f8e2c036e5a723fd8ee048ed3f8c3 0x33109f5
run_cast eth_getStorageAt 90d 0x833589fcd6edb6e08f4c7c32d4f71b54bda02913 0x7050c9e0f4ca769c69bd3a8ef740bc37934f8e2c036e5a723fd8ee048ed3f8c3 0x3097cf6
run_cast eth_getStorageAt 180d 0x833589fcd6edb6e08f4c7c32d4f71b54bda02913 0x7050c9e0f4ca769c69bd3a8ef740bc37934f8e2c036e5a723fd8ee048ed3f8c3 0x2ce2972
run_cast eth_getStorageAt 400d 0x833589fcd6edb6e08f4c7c32d4f71b54bda02913 0x7050c9e0f4ca769c69bd3a8ef740bc37934f8e2c036e5a723fd8ee048ed3f8c3 0x23d2478

# --- eth_getTransactionCount ---
run_cast eth_getTransactionCount 30d 0x7e05016d568d384b27c9198f536820905e38a4e9 0x33109f5
run_cast eth_getTransactionCount 90d 0xd13da05b9288ba4961973110594bd0fe3428791f 0x3097cf6
run_cast eth_getTransactionCount 180d 0x38c5b44829beacf7eaa608f7f7bc833603394aae 0x2ce2972
run_cast eth_getTransactionCount 400d 0x3f6976003383513f0c5b6f2022ededbbe77e4d38 0x23d2478

# --- eth_getCode ---
run_cast eth_getCode 30d 0x833589fcd6edb6e08f4c7c32d4f71b54bda02913 0x33109f5
run_cast eth_getCode 90d 0x833589fcd6edb6e08f4c7c32d4f71b54bda02913 0x3097cf6
run_cast eth_getCode 180d 0x833589fcd6edb6e08f4c7c32d4f71b54bda02913 0x2ce2972
run_cast eth_getCode 400d 0x833589fcd6edb6e08f4c7c32d4f71b54bda02913 0x23d2478

# --- eth_call ---
run_cast eth_call 30d '{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"}' 0x33109f5
run_cast eth_call 90d '{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"}' 0x3097cf6
run_cast eth_call 180d '{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"}' 0x2ce2972
run_cast eth_call 400d '{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"}' 0x23d2478

# --- eth_simulateV1 ---
run_cast eth_simulateV1 30d '{"blockStateCalls":[{"blockOverrides":{"time":"0x6aec70cf"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"}]}],"validation":false}' 0x33109f5
run_cast eth_simulateV1 90d '{"blockStateCalls":[{"blockOverrides":{"time":"0x6a9d56d1"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"}]}],"validation":false}' 0x3097cf6
run_cast eth_simulateV1 180d '{"blockStateCalls":[{"blockOverrides":{"time":"0x6a26afc9"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"}]}],"validation":false}' 0x2ce2972
run_cast eth_simulateV1 400d '{"blockStateCalls":[{"blockOverrides":{"time":"0x6904a5d5"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"}]}],"validation":false}' 0x23d2478

# --- eth_getTransactionByHash ---
run_cast eth_getTransactionByHash 30d 0x28757e496459976c52fdc7e72f4f89cab681fdcb9618240fd9bd030646399c39
run_cast eth_getTransactionByHash 90d 0xc511eaf54841f31801a4acea6cb5a41d63b8e747df10c082ffcb8697c9f5b702
run_cast eth_getTransactionByHash 180d 0x156e57205fc0bcb9ca7cc5d1f5b64c38e557f3cb8f94a16ff02289cf822377db
run_cast eth_getTransactionByHash 400d 0x3a3f86b7bbf8f88b90995015e9b482ab290915fb8574f71ebc2d250c2e21f2a6

# --- eth_getTransactionByBlockHashAndIndex ---
run_cast eth_getTransactionByBlockHashAndIndex 30d 0x888f65737cfb5e02d35bd00f20b5ec3259d5eb75248e1d94dd59434d16ae6585 0x1
run_cast eth_getTransactionByBlockHashAndIndex 90d 0x208e6107fba9edad73fec588850d9a437c5861fc495ec76f3ff0df24c2274fa8 0x1
run_cast eth_getTransactionByBlockHashAndIndex 180d 0xc049d551740108c20a845b1c3c813e3190f9d88dc895e3140cdb66b04dafa99e 0x1
run_cast eth_getTransactionByBlockHashAndIndex 400d 0xbd273fa2f13b78c1a434d7c8265217e5f8bf1607d8e9892e2841a40462739861 0x1

# --- eth_getTransactionByBlockNumberAndIndex ---
run_cast eth_getTransactionByBlockNumberAndIndex 30d 0x33109f5 0x1
run_cast eth_getTransactionByBlockNumberAndIndex 90d 0x3097cf6 0x1
run_cast eth_getTransactionByBlockNumberAndIndex 180d 0x2ce2972 0x1
run_cast eth_getTransactionByBlockNumberAndIndex 400d 0x23d2478 0x1

# --- eth_getTransactionReceipt ---
run_cast eth_getTransactionReceipt 30d 0x28757e496459976c52fdc7e72f4f89cab681fdcb9618240fd9bd030646399c39
run_cast eth_getTransactionReceipt 90d 0xc511eaf54841f31801a4acea6cb5a41d63b8e747df10c082ffcb8697c9f5b702
run_cast eth_getTransactionReceipt 180d 0x156e57205fc0bcb9ca7cc5d1f5b64c38e557f3cb8f94a16ff02289cf822377db
run_cast eth_getTransactionReceipt 400d 0x3a3f86b7bbf8f88b90995015e9b482ab290915fb8574f71ebc2d250c2e21f2a6

# --- eth_getLogs ---
run_cast eth_getLogs 30d '{"fromBlock":"0x33109f5","toBlock":"0x33109f5","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913"}'
run_cast eth_getLogs 90d '{"fromBlock":"0x3097cf6","toBlock":"0x3097cf6","address":"0x4200000000000000000000000000000000000006"}'
run_cast eth_getLogs 180d '{"fromBlock":"0x2ce2972","toBlock":"0x2ce2972","address":"0xcbb7c0000ab88b473b1f5afd9ef808440eed33bf"}'
run_cast eth_getLogs 400d '{"fromBlock":"0x23d2478","toBlock":"0x23d2478","address":"0x940181a94a35a4569e4529a3cdfb74e38fd98631"}'

# --- eth_getFilterLogs ---
run_cast_filter_logs 30d '{"fromBlock":"0x33109f5","toBlock":"0x33109f5","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913"}'
run_cast_filter_logs 90d '{"fromBlock":"0x3097cf6","toBlock":"0x3097cf6","address":"0x4200000000000000000000000000000000000006"}'
run_cast_filter_logs 180d '{"fromBlock":"0x2ce2972","toBlock":"0x2ce2972","address":"0xcbb7c0000ab88b473b1f5afd9ef808440eed33bf"}'
run_cast_filter_logs 400d '{"fromBlock":"0x23d2478","toBlock":"0x23d2478","address":"0x940181a94a35a4569e4529a3cdfb74e38fd98631"}'

# --- debug_traceTransaction ---
run_cast debug_traceTransaction 30d 0x28757e496459976c52fdc7e72f4f89cab681fdcb9618240fd9bd030646399c39 '{"tracer":"callTracer"}'
run_cast debug_traceTransaction 90d 0xc511eaf54841f31801a4acea6cb5a41d63b8e747df10c082ffcb8697c9f5b702 '{"tracer":"callTracer"}'
run_cast debug_traceTransaction 180d 0x156e57205fc0bcb9ca7cc5d1f5b64c38e557f3cb8f94a16ff02289cf822377db '{"tracer":"callTracer"}'
run_cast debug_traceTransaction 400d 0x3a3f86b7bbf8f88b90995015e9b482ab290915fb8574f71ebc2d250c2e21f2a6 '{"tracer":"callTracer"}'

# --- debug_traceBlockByNumber ---
run_cast debug_traceBlockByNumber 30d 0x33109f5 '{"tracer":"callTracer"}'
run_cast debug_traceBlockByNumber 90d 0x3097cf6 '{"tracer":"callTracer"}'
run_cast debug_traceBlockByNumber 180d 0x2ce2972 '{"tracer":"callTracer"}'
run_cast debug_traceBlockByNumber 400d 0x23d2478 '{"tracer":"callTracer"}'

# --- trace_block ---
run_cast trace_block 30d 0x33109f5
run_cast trace_block 90d 0x3097cf6
run_cast trace_block 180d 0x2ce2972
run_cast trace_block 400d 0x23d2478
