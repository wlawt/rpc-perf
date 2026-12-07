#!/usr/bin/env bash
# Auto-generated from fixtures/base_mainnet.json. Do not hardcode RPC URLs here.
# Usage:
#   ./scripts/curl_examples.sh [candidate|reference] [method_filter] [age_filter]
# Example:
#   ./scripts/curl_examples.sh candidate eth_call 90d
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

run_curl() {
  local method="$1"
  local age="$2"
  local payload="$3"
  should_run "${method}" "${age}" || return 0
  echo "=== ${method} (${age}) ==="
  curl -sS --max-time 30 -X POST "${ENDPOINT}" \
    -H 'Content-Type: application/json' \
    -d "${payload}" | head -c 300
  echo ""
}

run_curl_filter_logs() {
  local age="$1"
  local filter_payload="$2"
  should_run "eth_getFilterLogs" "${age}" || return 0
  echo "=== eth_getFilterLogs (${age}) ==="
  local fid
  fid="$(curl -sS --max-time 30 -X POST "${ENDPOINT}" \
    -H 'Content-Type: application/json' \
    -d "${filter_payload}" | jq -r '.result // empty')"
  if [[ -z "${fid}" ]]; then
    echo "eth_newFilter failed"
    return 0
  fi
  curl -sS --max-time 30 -X POST "${ENDPOINT}" \
    -H 'Content-Type: application/json' \
    -d "{\"jsonrpc\":\"2.0\",\"id\":2,\"method\":\"eth_getFilterLogs\",\"params\":[\"${fid}\"]}" | head -c 300
  echo ""
  curl -sS --max-time 30 -X POST "${ENDPOINT}" \
    -H 'Content-Type: application/json' \
    -d "{\"jsonrpc\":\"2.0\",\"id\":3,\"method\":\"eth_uninstallFilter\",\"params\":[\"${fid}\"]}" >/dev/null || true
}


# --- eth_feeHistory ---
run_curl eth_feeHistory 30d '{"jsonrpc":"2.0","id":1,"method":"eth_feeHistory","params":["0x5","0x33109f5",[25,50,75]]}'
run_curl eth_feeHistory 90d '{"jsonrpc":"2.0","id":1,"method":"eth_feeHistory","params":["0x5","0x3097cf6",[25,50,75]]}'
run_curl eth_feeHistory 180d '{"jsonrpc":"2.0","id":1,"method":"eth_feeHistory","params":["0x5","0x2ce2972",[25,50,75]]}'
run_curl eth_feeHistory 400d '{"jsonrpc":"2.0","id":1,"method":"eth_feeHistory","params":["0x5","0x23d2478",[25,50,75]]}'

# --- eth_getBlockByHash ---
run_curl eth_getBlockByHash 30d '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockByHash","params":["0x888f65737cfb5e02d35bd00f20b5ec3259d5eb75248e1d94dd59434d16ae6585",false]}'
run_curl eth_getBlockByHash 90d '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockByHash","params":["0x208e6107fba9edad73fec588850d9a437c5861fc495ec76f3ff0df24c2274fa8",false]}'
run_curl eth_getBlockByHash 180d '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockByHash","params":["0xc049d551740108c20a845b1c3c813e3190f9d88dc895e3140cdb66b04dafa99e",false]}'
run_curl eth_getBlockByHash 400d '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockByHash","params":["0xbd273fa2f13b78c1a434d7c8265217e5f8bf1607d8e9892e2841a40462739861",false]}'

# --- eth_getBlockByNumber ---
run_curl eth_getBlockByNumber 30d '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockByNumber","params":["0x33109f5",false]}'
run_curl eth_getBlockByNumber 90d '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockByNumber","params":["0x3097cf6",false]}'
run_curl eth_getBlockByNumber 180d '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockByNumber","params":["0x2ce2972",false]}'
run_curl eth_getBlockByNumber 400d '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockByNumber","params":["0x23d2478",false]}'

# --- eth_getBlockReceipts ---
run_curl eth_getBlockReceipts 30d '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockReceipts","params":["0x33109f5"]}'
run_curl eth_getBlockReceipts 90d '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockReceipts","params":["0x3097cf6"]}'
run_curl eth_getBlockReceipts 180d '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockReceipts","params":["0x2ce2972"]}'
run_curl eth_getBlockReceipts 400d '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockReceipts","params":["0x23d2478"]}'

# --- eth_getBlockTransactionCountByHash ---
run_curl eth_getBlockTransactionCountByHash 30d '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockTransactionCountByHash","params":["0x888f65737cfb5e02d35bd00f20b5ec3259d5eb75248e1d94dd59434d16ae6585"]}'
run_curl eth_getBlockTransactionCountByHash 90d '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockTransactionCountByHash","params":["0x208e6107fba9edad73fec588850d9a437c5861fc495ec76f3ff0df24c2274fa8"]}'
run_curl eth_getBlockTransactionCountByHash 180d '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockTransactionCountByHash","params":["0xc049d551740108c20a845b1c3c813e3190f9d88dc895e3140cdb66b04dafa99e"]}'
run_curl eth_getBlockTransactionCountByHash 400d '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockTransactionCountByHash","params":["0xbd273fa2f13b78c1a434d7c8265217e5f8bf1607d8e9892e2841a40462739861"]}'

# --- eth_getBlockTransactionCountByNumber ---
run_curl eth_getBlockTransactionCountByNumber 30d '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockTransactionCountByNumber","params":["0x33109f5"]}'
run_curl eth_getBlockTransactionCountByNumber 90d '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockTransactionCountByNumber","params":["0x3097cf6"]}'
run_curl eth_getBlockTransactionCountByNumber 180d '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockTransactionCountByNumber","params":["0x2ce2972"]}'
run_curl eth_getBlockTransactionCountByNumber 400d '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockTransactionCountByNumber","params":["0x23d2478"]}'

# --- eth_getBalance ---
run_curl eth_getBalance 30d '{"jsonrpc":"2.0","id":1,"method":"eth_getBalance","params":["0x7e05016d568d384b27c9198f536820905e38a4e9","0x33109f5"]}'
run_curl eth_getBalance 90d '{"jsonrpc":"2.0","id":1,"method":"eth_getBalance","params":["0xd13da05b9288ba4961973110594bd0fe3428791f","0x3097cf6"]}'
run_curl eth_getBalance 180d '{"jsonrpc":"2.0","id":1,"method":"eth_getBalance","params":["0x38c5b44829beacf7eaa608f7f7bc833603394aae","0x2ce2972"]}'
run_curl eth_getBalance 400d '{"jsonrpc":"2.0","id":1,"method":"eth_getBalance","params":["0x3f6976003383513f0c5b6f2022ededbbe77e4d38","0x23d2478"]}'

# --- eth_getStorageAt ---
run_curl eth_getStorageAt 30d '{"jsonrpc":"2.0","id":1,"method":"eth_getStorageAt","params":["0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","0x7050c9e0f4ca769c69bd3a8ef740bc37934f8e2c036e5a723fd8ee048ed3f8c3","0x33109f5"]}'
run_curl eth_getStorageAt 90d '{"jsonrpc":"2.0","id":1,"method":"eth_getStorageAt","params":["0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","0x7050c9e0f4ca769c69bd3a8ef740bc37934f8e2c036e5a723fd8ee048ed3f8c3","0x3097cf6"]}'
run_curl eth_getStorageAt 180d '{"jsonrpc":"2.0","id":1,"method":"eth_getStorageAt","params":["0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","0x7050c9e0f4ca769c69bd3a8ef740bc37934f8e2c036e5a723fd8ee048ed3f8c3","0x2ce2972"]}'
run_curl eth_getStorageAt 400d '{"jsonrpc":"2.0","id":1,"method":"eth_getStorageAt","params":["0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","0x7050c9e0f4ca769c69bd3a8ef740bc37934f8e2c036e5a723fd8ee048ed3f8c3","0x23d2478"]}'

# --- eth_getTransactionCount ---
run_curl eth_getTransactionCount 30d '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionCount","params":["0x7e05016d568d384b27c9198f536820905e38a4e9","0x33109f5"]}'
run_curl eth_getTransactionCount 90d '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionCount","params":["0xd13da05b9288ba4961973110594bd0fe3428791f","0x3097cf6"]}'
run_curl eth_getTransactionCount 180d '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionCount","params":["0x38c5b44829beacf7eaa608f7f7bc833603394aae","0x2ce2972"]}'
run_curl eth_getTransactionCount 400d '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionCount","params":["0x3f6976003383513f0c5b6f2022ededbbe77e4d38","0x23d2478"]}'

# --- eth_getCode ---
run_curl eth_getCode 30d '{"jsonrpc":"2.0","id":1,"method":"eth_getCode","params":["0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","0x33109f5"]}'
run_curl eth_getCode 90d '{"jsonrpc":"2.0","id":1,"method":"eth_getCode","params":["0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","0x3097cf6"]}'
run_curl eth_getCode 180d '{"jsonrpc":"2.0","id":1,"method":"eth_getCode","params":["0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","0x2ce2972"]}'
run_curl eth_getCode 400d '{"jsonrpc":"2.0","id":1,"method":"eth_getCode","params":["0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","0x23d2478"]}'

# --- eth_call ---
run_curl eth_call 30d '{"jsonrpc":"2.0","id":1,"method":"eth_call","params":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"},"0x33109f5"]}'
run_curl eth_call 90d '{"jsonrpc":"2.0","id":1,"method":"eth_call","params":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"},"0x3097cf6"]}'
run_curl eth_call 180d '{"jsonrpc":"2.0","id":1,"method":"eth_call","params":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"},"0x2ce2972"]}'
run_curl eth_call 400d '{"jsonrpc":"2.0","id":1,"method":"eth_call","params":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"},"0x23d2478"]}'

# --- eth_simulateV1 ---
run_curl eth_simulateV1 30d '{"jsonrpc":"2.0","id":1,"method":"eth_simulateV1","params":[{"blockStateCalls":[{"blockOverrides":{"time":"0x6aec70cf"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"}]}],"validation":false},"0x33109f5"]}'
run_curl eth_simulateV1 90d '{"jsonrpc":"2.0","id":1,"method":"eth_simulateV1","params":[{"blockStateCalls":[{"blockOverrides":{"time":"0x6a9d56d1"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"}]}],"validation":false},"0x3097cf6"]}'
run_curl eth_simulateV1 180d '{"jsonrpc":"2.0","id":1,"method":"eth_simulateV1","params":[{"blockStateCalls":[{"blockOverrides":{"time":"0x6a26afc9"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"}]}],"validation":false},"0x2ce2972"]}'
run_curl eth_simulateV1 400d '{"jsonrpc":"2.0","id":1,"method":"eth_simulateV1","params":[{"blockStateCalls":[{"blockOverrides":{"time":"0x6904a5d5"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"}]}],"validation":false},"0x23d2478"]}'

# --- eth_getTransactionByHash ---
run_curl eth_getTransactionByHash 30d '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByHash","params":["0x28757e496459976c52fdc7e72f4f89cab681fdcb9618240fd9bd030646399c39"]}'
run_curl eth_getTransactionByHash 90d '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByHash","params":["0xc511eaf54841f31801a4acea6cb5a41d63b8e747df10c082ffcb8697c9f5b702"]}'
run_curl eth_getTransactionByHash 180d '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByHash","params":["0x156e57205fc0bcb9ca7cc5d1f5b64c38e557f3cb8f94a16ff02289cf822377db"]}'
run_curl eth_getTransactionByHash 400d '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByHash","params":["0x3a3f86b7bbf8f88b90995015e9b482ab290915fb8574f71ebc2d250c2e21f2a6"]}'

# --- eth_getTransactionByBlockHashAndIndex ---
run_curl eth_getTransactionByBlockHashAndIndex 30d '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockHashAndIndex","params":["0x888f65737cfb5e02d35bd00f20b5ec3259d5eb75248e1d94dd59434d16ae6585","0x1"]}'
run_curl eth_getTransactionByBlockHashAndIndex 90d '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockHashAndIndex","params":["0x208e6107fba9edad73fec588850d9a437c5861fc495ec76f3ff0df24c2274fa8","0x1"]}'
run_curl eth_getTransactionByBlockHashAndIndex 180d '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockHashAndIndex","params":["0xc049d551740108c20a845b1c3c813e3190f9d88dc895e3140cdb66b04dafa99e","0x1"]}'
run_curl eth_getTransactionByBlockHashAndIndex 400d '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockHashAndIndex","params":["0xbd273fa2f13b78c1a434d7c8265217e5f8bf1607d8e9892e2841a40462739861","0x1"]}'

# --- eth_getTransactionByBlockNumberAndIndex ---
run_curl eth_getTransactionByBlockNumberAndIndex 30d '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockNumberAndIndex","params":["0x33109f5","0x1"]}'
run_curl eth_getTransactionByBlockNumberAndIndex 90d '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockNumberAndIndex","params":["0x3097cf6","0x1"]}'
run_curl eth_getTransactionByBlockNumberAndIndex 180d '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockNumberAndIndex","params":["0x2ce2972","0x1"]}'
run_curl eth_getTransactionByBlockNumberAndIndex 400d '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockNumberAndIndex","params":["0x23d2478","0x1"]}'

# --- eth_getTransactionReceipt ---
run_curl eth_getTransactionReceipt 30d '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionReceipt","params":["0x28757e496459976c52fdc7e72f4f89cab681fdcb9618240fd9bd030646399c39"]}'
run_curl eth_getTransactionReceipt 90d '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionReceipt","params":["0xc511eaf54841f31801a4acea6cb5a41d63b8e747df10c082ffcb8697c9f5b702"]}'
run_curl eth_getTransactionReceipt 180d '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionReceipt","params":["0x156e57205fc0bcb9ca7cc5d1f5b64c38e557f3cb8f94a16ff02289cf822377db"]}'
run_curl eth_getTransactionReceipt 400d '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionReceipt","params":["0x3a3f86b7bbf8f88b90995015e9b482ab290915fb8574f71ebc2d250c2e21f2a6"]}'

# --- eth_getLogs ---
run_curl eth_getLogs 30d '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x33109f5","toBlock":"0x33109f5","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913"}]}'
run_curl eth_getLogs 90d '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x3097cf6","toBlock":"0x3097cf6","address":"0x4200000000000000000000000000000000000006"}]}'
run_curl eth_getLogs 180d '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x2ce2972","toBlock":"0x2ce2972","address":"0xcbb7c0000ab88b473b1f5afd9ef808440eed33bf"}]}'
run_curl eth_getLogs 400d '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x23d2478","toBlock":"0x23d2478","address":"0x940181a94a35a4569e4529a3cdfb74e38fd98631"}]}'

# --- eth_getFilterLogs ---
run_curl_filter_logs 30d '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x33109f5","toBlock":"0x33109f5","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913"}]}'
run_curl_filter_logs 90d '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x3097cf6","toBlock":"0x3097cf6","address":"0x4200000000000000000000000000000000000006"}]}'
run_curl_filter_logs 180d '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x2ce2972","toBlock":"0x2ce2972","address":"0xcbb7c0000ab88b473b1f5afd9ef808440eed33bf"}]}'
run_curl_filter_logs 400d '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x23d2478","toBlock":"0x23d2478","address":"0x940181a94a35a4569e4529a3cdfb74e38fd98631"}]}'

# --- debug_traceTransaction ---
run_curl debug_traceTransaction 30d '{"jsonrpc":"2.0","id":1,"method":"debug_traceTransaction","params":["0x28757e496459976c52fdc7e72f4f89cab681fdcb9618240fd9bd030646399c39",{"tracer":"callTracer"}]}'
run_curl debug_traceTransaction 90d '{"jsonrpc":"2.0","id":1,"method":"debug_traceTransaction","params":["0xc511eaf54841f31801a4acea6cb5a41d63b8e747df10c082ffcb8697c9f5b702",{"tracer":"callTracer"}]}'
run_curl debug_traceTransaction 180d '{"jsonrpc":"2.0","id":1,"method":"debug_traceTransaction","params":["0x156e57205fc0bcb9ca7cc5d1f5b64c38e557f3cb8f94a16ff02289cf822377db",{"tracer":"callTracer"}]}'
run_curl debug_traceTransaction 400d '{"jsonrpc":"2.0","id":1,"method":"debug_traceTransaction","params":["0x3a3f86b7bbf8f88b90995015e9b482ab290915fb8574f71ebc2d250c2e21f2a6",{"tracer":"callTracer"}]}'

# --- debug_traceBlockByNumber ---
run_curl debug_traceBlockByNumber 30d '{"jsonrpc":"2.0","id":1,"method":"debug_traceBlockByNumber","params":["0x33109f5",{"tracer":"callTracer"}]}'
run_curl debug_traceBlockByNumber 90d '{"jsonrpc":"2.0","id":1,"method":"debug_traceBlockByNumber","params":["0x3097cf6",{"tracer":"callTracer"}]}'
run_curl debug_traceBlockByNumber 180d '{"jsonrpc":"2.0","id":1,"method":"debug_traceBlockByNumber","params":["0x2ce2972",{"tracer":"callTracer"}]}'
run_curl debug_traceBlockByNumber 400d '{"jsonrpc":"2.0","id":1,"method":"debug_traceBlockByNumber","params":["0x23d2478",{"tracer":"callTracer"}]}'

# --- trace_block ---
run_curl trace_block 30d '{"jsonrpc":"2.0","id":1,"method":"trace_block","params":["0x33109f5"]}'
run_curl trace_block 90d '{"jsonrpc":"2.0","id":1,"method":"trace_block","params":["0x3097cf6"]}'
run_curl trace_block 180d '{"jsonrpc":"2.0","id":1,"method":"trace_block","params":["0x2ce2972"]}'
run_curl trace_block 400d '{"jsonrpc":"2.0","id":1,"method":"trace_block","params":["0x23d2478"]}'
