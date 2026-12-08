#!/usr/bin/env bash
# Auto-generated from fixtures/base_mainnet.json. Do not hardcode RPC URLs here.
# Usage:
#   ./scripts/curl_examples.sh [candidate|reference] [method_filter] [age_filter] [variant_filter]
# Example:
#   ./scripts/curl_examples.sh candidate eth_getLogs 30d range_200_usdc_approval
set -euo pipefail

TARGET="${1:-candidate}"
METHOD_FILTER="${2:-}"
AGE_FILTER="${3:-}"
VARIANT_FILTER="${4:-}"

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
  echo "Usage: $0 [candidate|reference] [method_filter] [age_filter] [variant_filter]" >&2
  exit 1
fi

should_run() {
  local method="$1"
  local age="$2"
  local variant="$3"
  [[ -n "${METHOD_FILTER}" && "${METHOD_FILTER}" != "${method}" ]] && return 1
  [[ -n "${AGE_FILTER}" && "${AGE_FILTER}" != "${age}" ]] && return 1
  [[ -n "${VARIANT_FILTER}" && "${VARIANT_FILTER}" != "${variant}" ]] && return 1
  return 0
}

run_curl() {
  local method="$1"
  local age="$2"
  local variant="$3"
  local payload="$4"
  should_run "${method}" "${age}" "${variant}" || return 0
  echo "=== ${method} (${age} / ${variant}) ==="
  curl -sS --max-time 60 -X POST "${ENDPOINT}" \
    -H 'Content-Type: application/json' \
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
  fid="$(curl -sS --max-time 60 -X POST "${ENDPOINT}" \
    -H 'Content-Type: application/json' \
    -d "${filter_payload}" | jq -r '.result // empty')"
  if [[ -z "${fid}" ]]; then
    echo "eth_newFilter failed"
    return 0
  fi
  curl -sS --max-time 60 -X POST "${ENDPOINT}" \
    -H 'Content-Type: application/json' \
    -d "{\"jsonrpc\":\"2.0\",\"id\":2,\"method\":\"eth_getFilterLogs\",\"params\":[\"${fid}\"]}" | head -c 300
  echo ""
  curl -sS --max-time 60 -X POST "${ENDPOINT}" \
    -H 'Content-Type: application/json' \
    -d "{\"jsonrpc\":\"2.0\",\"id\":3,\"method\":\"eth_uninstallFilter\",\"params\":[\"${fid}\"]}" >/dev/null || true
}


# --- eth_feeHistory ---
run_curl eth_feeHistory 30d blocks_5 '{"jsonrpc":"2.0","id":1,"method":"eth_feeHistory","params":["0x5","0x343f523",[25,50,75]]}'
run_curl eth_feeHistory 30d blocks_50 '{"jsonrpc":"2.0","id":1,"method":"eth_feeHistory","params":["0x32","0x343f523",[10,25,50,75,90]]}'
run_curl eth_feeHistory 30d blocks_256 '{"jsonrpc":"2.0","id":1,"method":"eth_feeHistory","params":["0x100","0x343f523",[10,50,90]]}'
run_curl eth_feeHistory 30d blocks_1024 '{"jsonrpc":"2.0","id":1,"method":"eth_feeHistory","params":["0x400","0x343f523",[]]}'
run_curl eth_feeHistory 90d blocks_5 '{"jsonrpc":"2.0","id":1,"method":"eth_feeHistory","params":["0x5","0x30b67ac",[25,50,75]]}'
run_curl eth_feeHistory 90d blocks_50 '{"jsonrpc":"2.0","id":1,"method":"eth_feeHistory","params":["0x32","0x30b67ac",[10,25,50,75,90]]}'
run_curl eth_feeHistory 90d blocks_256 '{"jsonrpc":"2.0","id":1,"method":"eth_feeHistory","params":["0x100","0x30b67ac",[10,50,90]]}'
run_curl eth_feeHistory 90d blocks_1024 '{"jsonrpc":"2.0","id":1,"method":"eth_feeHistory","params":["0x400","0x30b67ac",[]]}'
run_curl eth_feeHistory 180d blocks_5 '{"jsonrpc":"2.0","id":1,"method":"eth_feeHistory","params":["0x5","0x2d051c3",[25,50,75]]}'
run_curl eth_feeHistory 180d blocks_50 '{"jsonrpc":"2.0","id":1,"method":"eth_feeHistory","params":["0x32","0x2d051c3",[10,25,50,75,90]]}'
run_curl eth_feeHistory 180d blocks_256 '{"jsonrpc":"2.0","id":1,"method":"eth_feeHistory","params":["0x100","0x2d051c3",[10,50,90]]}'
run_curl eth_feeHistory 180d blocks_1024 '{"jsonrpc":"2.0","id":1,"method":"eth_feeHistory","params":["0x400","0x2d051c3",[]]}'
run_curl eth_feeHistory 400d blocks_5 '{"jsonrpc":"2.0","id":1,"method":"eth_feeHistory","params":["0x5","0x23f48ea",[25,50,75]]}'
run_curl eth_feeHistory 400d blocks_50 '{"jsonrpc":"2.0","id":1,"method":"eth_feeHistory","params":["0x32","0x23f48ea",[10,25,50,75,90]]}'
run_curl eth_feeHistory 400d blocks_256 '{"jsonrpc":"2.0","id":1,"method":"eth_feeHistory","params":["0x100","0x23f48ea",[10,50,90]]}'
run_curl eth_feeHistory 400d blocks_1024 '{"jsonrpc":"2.0","id":1,"method":"eth_feeHistory","params":["0x400","0x23f48ea",[]]}'

# --- eth_getBlockByHash ---
run_curl eth_getBlockByHash 30d tx_hashes '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockByHash","params":["0xcb213b0479f0db22520c656bca5e1d5938c960cdc18b6e4e65db58da142c5f60",false]}'
run_curl eth_getBlockByHash 30d full_txs '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockByHash","params":["0xcb213b0479f0db22520c656bca5e1d5938c960cdc18b6e4e65db58da142c5f60",true]}'
run_curl eth_getBlockByHash 90d tx_hashes '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockByHash","params":["0x3cb35de93a2b21ed06b17302575bb7ffc415d42ef96e8dd938dbb2a9b3ad64db",false]}'
run_curl eth_getBlockByHash 90d full_txs '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockByHash","params":["0x3cb35de93a2b21ed06b17302575bb7ffc415d42ef96e8dd938dbb2a9b3ad64db",true]}'
run_curl eth_getBlockByHash 180d tx_hashes '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockByHash","params":["0x81cbef2cd5cb5625072a5d4d102232164957378daf8288b6f9d3cbbdef3b562c",false]}'
run_curl eth_getBlockByHash 180d full_txs '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockByHash","params":["0x81cbef2cd5cb5625072a5d4d102232164957378daf8288b6f9d3cbbdef3b562c",true]}'
run_curl eth_getBlockByHash 400d tx_hashes '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockByHash","params":["0xee87f75afc14a8cea2886313ecd6d885c19f57d7af0065f7104a9e303750a210",false]}'
run_curl eth_getBlockByHash 400d full_txs '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockByHash","params":["0xee87f75afc14a8cea2886313ecd6d885c19f57d7af0065f7104a9e303750a210",true]}'

# --- eth_getBlockByNumber ---
run_curl eth_getBlockByNumber 30d tx_hashes '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockByNumber","params":["0x343f523",false]}'
run_curl eth_getBlockByNumber 30d full_txs '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockByNumber","params":["0x343f523",true]}'
run_curl eth_getBlockByNumber 90d tx_hashes '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockByNumber","params":["0x30b67ac",false]}'
run_curl eth_getBlockByNumber 90d full_txs '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockByNumber","params":["0x30b67ac",true]}'
run_curl eth_getBlockByNumber 180d tx_hashes '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockByNumber","params":["0x2d051c3",false]}'
run_curl eth_getBlockByNumber 180d full_txs '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockByNumber","params":["0x2d051c3",true]}'
run_curl eth_getBlockByNumber 400d tx_hashes '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockByNumber","params":["0x23f48ea",false]}'
run_curl eth_getBlockByNumber 400d full_txs '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockByNumber","params":["0x23f48ea",true]}'

# --- eth_getBlockReceipts ---
run_curl eth_getBlockReceipts 30d default '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockReceipts","params":["0x343f523"]}'
run_curl eth_getBlockReceipts 90d default '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockReceipts","params":["0x30b67ac"]}'
run_curl eth_getBlockReceipts 180d default '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockReceipts","params":["0x2d051c3"]}'
run_curl eth_getBlockReceipts 400d default '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockReceipts","params":["0x23f48ea"]}'

# --- eth_getBlockTransactionCountByHash ---
run_curl eth_getBlockTransactionCountByHash 30d default '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockTransactionCountByHash","params":["0xcb213b0479f0db22520c656bca5e1d5938c960cdc18b6e4e65db58da142c5f60"]}'
run_curl eth_getBlockTransactionCountByHash 90d default '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockTransactionCountByHash","params":["0x3cb35de93a2b21ed06b17302575bb7ffc415d42ef96e8dd938dbb2a9b3ad64db"]}'
run_curl eth_getBlockTransactionCountByHash 180d default '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockTransactionCountByHash","params":["0x81cbef2cd5cb5625072a5d4d102232164957378daf8288b6f9d3cbbdef3b562c"]}'
run_curl eth_getBlockTransactionCountByHash 400d default '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockTransactionCountByHash","params":["0xee87f75afc14a8cea2886313ecd6d885c19f57d7af0065f7104a9e303750a210"]}'

# --- eth_getBlockTransactionCountByNumber ---
run_curl eth_getBlockTransactionCountByNumber 30d default '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockTransactionCountByNumber","params":["0x343f523"]}'
run_curl eth_getBlockTransactionCountByNumber 90d default '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockTransactionCountByNumber","params":["0x30b67ac"]}'
run_curl eth_getBlockTransactionCountByNumber 180d default '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockTransactionCountByNumber","params":["0x2d051c3"]}'
run_curl eth_getBlockTransactionCountByNumber 400d default '{"jsonrpc":"2.0","id":1,"method":"eth_getBlockTransactionCountByNumber","params":["0x23f48ea"]}'

# --- eth_getBalance ---
run_curl eth_getBalance 30d sender '{"jsonrpc":"2.0","id":1,"method":"eth_getBalance","params":["0xcbd8eae56e5d51c82e9b901ff535906077c5ab32","0x343f523"]}'
run_curl eth_getBalance 30d alt_sender '{"jsonrpc":"2.0","id":1,"method":"eth_getBalance","params":["0x18cd7ed13195cdf36f32fc40a9812f6e58c907df","0x343f523"]}'
run_curl eth_getBalance 30d contract '{"jsonrpc":"2.0","id":1,"method":"eth_getBalance","params":["0x2fb5264bfc51f612f824f369869348db87927b24","0x343f523"]}'
run_curl eth_getBalance 90d sender '{"jsonrpc":"2.0","id":1,"method":"eth_getBalance","params":["0x3304e22ddaa22bcdc5fca2269b418046ae7b566a","0x30b67ac"]}'
run_curl eth_getBalance 90d alt_sender '{"jsonrpc":"2.0","id":1,"method":"eth_getBalance","params":["0x1f6791653247bf9c8c09598e6b1a1aec3aaec957","0x30b67ac"]}'
run_curl eth_getBalance 90d contract '{"jsonrpc":"2.0","id":1,"method":"eth_getBalance","params":["0xee7ae85f2fe2239e27d9c1e23fffe168d63b4055","0x30b67ac"]}'
run_curl eth_getBalance 180d sender '{"jsonrpc":"2.0","id":1,"method":"eth_getBalance","params":["0xe1b2fd7fc19f80e6651a7ebc131642b19ac25aeb","0x2d051c3"]}'
run_curl eth_getBalance 180d alt_sender '{"jsonrpc":"2.0","id":1,"method":"eth_getBalance","params":["0x3304e22ddaa22bcdc5fca2269b418046ae7b566a","0x2d051c3"]}'
run_curl eth_getBalance 180d contract '{"jsonrpc":"2.0","id":1,"method":"eth_getBalance","params":["0xee7ae85f2fe2239e27d9c1e23fffe168d63b4055","0x2d051c3"]}'
run_curl eth_getBalance 400d sender '{"jsonrpc":"2.0","id":1,"method":"eth_getBalance","params":["0x3ed07339609eed989814b3edbf96a1a951a11afe","0x23f48ea"]}'
run_curl eth_getBalance 400d alt_sender '{"jsonrpc":"2.0","id":1,"method":"eth_getBalance","params":["0x32b9175ec513aa73164613e573658b3fdde706ec","0x23f48ea"]}'
run_curl eth_getBalance 400d contract '{"jsonrpc":"2.0","id":1,"method":"eth_getBalance","params":["0x54c960a308180f35751e413b123f956a2b0c6dd1","0x23f48ea"]}'

# --- eth_getStorageAt ---
run_curl eth_getStorageAt 30d usdc_impl '{"jsonrpc":"2.0","id":1,"method":"eth_getStorageAt","params":["0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","0x7050c9e0f4ca769c69bd3a8ef740bc37934f8e2c036e5a723fd8ee048ed3f8c3","0x343f523"]}'
run_curl eth_getStorageAt 30d block_contract_slot0 '{"jsonrpc":"2.0","id":1,"method":"eth_getStorageAt","params":["0x2fb5264bfc51f612f824f369869348db87927b24","0x0","0x343f523"]}'
run_curl eth_getStorageAt 30d usdc_slot0 '{"jsonrpc":"2.0","id":1,"method":"eth_getStorageAt","params":["0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","0x0","0x343f523"]}'
run_curl eth_getStorageAt 90d usdc_impl '{"jsonrpc":"2.0","id":1,"method":"eth_getStorageAt","params":["0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","0x7050c9e0f4ca769c69bd3a8ef740bc37934f8e2c036e5a723fd8ee048ed3f8c3","0x30b67ac"]}'
run_curl eth_getStorageAt 90d block_contract_slot0 '{"jsonrpc":"2.0","id":1,"method":"eth_getStorageAt","params":["0xee7ae85f2fe2239e27d9c1e23fffe168d63b4055","0x0","0x30b67ac"]}'
run_curl eth_getStorageAt 90d usdc_slot0 '{"jsonrpc":"2.0","id":1,"method":"eth_getStorageAt","params":["0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","0x0","0x30b67ac"]}'
run_curl eth_getStorageAt 180d usdc_impl '{"jsonrpc":"2.0","id":1,"method":"eth_getStorageAt","params":["0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","0x7050c9e0f4ca769c69bd3a8ef740bc37934f8e2c036e5a723fd8ee048ed3f8c3","0x2d051c3"]}'
run_curl eth_getStorageAt 180d block_contract_slot0 '{"jsonrpc":"2.0","id":1,"method":"eth_getStorageAt","params":["0xee7ae85f2fe2239e27d9c1e23fffe168d63b4055","0x0","0x2d051c3"]}'
run_curl eth_getStorageAt 180d usdc_slot0 '{"jsonrpc":"2.0","id":1,"method":"eth_getStorageAt","params":["0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","0x0","0x2d051c3"]}'
run_curl eth_getStorageAt 400d usdc_impl '{"jsonrpc":"2.0","id":1,"method":"eth_getStorageAt","params":["0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","0x7050c9e0f4ca769c69bd3a8ef740bc37934f8e2c036e5a723fd8ee048ed3f8c3","0x23f48ea"]}'
run_curl eth_getStorageAt 400d block_contract_slot0 '{"jsonrpc":"2.0","id":1,"method":"eth_getStorageAt","params":["0x54c960a308180f35751e413b123f956a2b0c6dd1","0x0","0x23f48ea"]}'
run_curl eth_getStorageAt 400d usdc_slot0 '{"jsonrpc":"2.0","id":1,"method":"eth_getStorageAt","params":["0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","0x0","0x23f48ea"]}'

# --- eth_getTransactionCount ---
run_curl eth_getTransactionCount 30d sender '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionCount","params":["0xcbd8eae56e5d51c82e9b901ff535906077c5ab32","0x343f523"]}'
run_curl eth_getTransactionCount 30d alt_sender '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionCount","params":["0x18cd7ed13195cdf36f32fc40a9812f6e58c907df","0x343f523"]}'
run_curl eth_getTransactionCount 30d contract '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionCount","params":["0x2fb5264bfc51f612f824f369869348db87927b24","0x343f523"]}'
run_curl eth_getTransactionCount 90d sender '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionCount","params":["0x3304e22ddaa22bcdc5fca2269b418046ae7b566a","0x30b67ac"]}'
run_curl eth_getTransactionCount 90d alt_sender '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionCount","params":["0x1f6791653247bf9c8c09598e6b1a1aec3aaec957","0x30b67ac"]}'
run_curl eth_getTransactionCount 90d contract '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionCount","params":["0xee7ae85f2fe2239e27d9c1e23fffe168d63b4055","0x30b67ac"]}'
run_curl eth_getTransactionCount 180d sender '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionCount","params":["0xe1b2fd7fc19f80e6651a7ebc131642b19ac25aeb","0x2d051c3"]}'
run_curl eth_getTransactionCount 180d alt_sender '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionCount","params":["0x3304e22ddaa22bcdc5fca2269b418046ae7b566a","0x2d051c3"]}'
run_curl eth_getTransactionCount 180d contract '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionCount","params":["0xee7ae85f2fe2239e27d9c1e23fffe168d63b4055","0x2d051c3"]}'
run_curl eth_getTransactionCount 400d sender '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionCount","params":["0x3ed07339609eed989814b3edbf96a1a951a11afe","0x23f48ea"]}'
run_curl eth_getTransactionCount 400d alt_sender '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionCount","params":["0x32b9175ec513aa73164613e573658b3fdde706ec","0x23f48ea"]}'
run_curl eth_getTransactionCount 400d contract '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionCount","params":["0x54c960a308180f35751e413b123f956a2b0c6dd1","0x23f48ea"]}'

# --- eth_getCode ---
run_curl eth_getCode 30d usdc_proxy '{"jsonrpc":"2.0","id":1,"method":"eth_getCode","params":["0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","0x343f523"]}'
run_curl eth_getCode 30d block_contract '{"jsonrpc":"2.0","id":1,"method":"eth_getCode","params":["0x2fb5264bfc51f612f824f369869348db87927b24","0x343f523"]}'
run_curl eth_getCode 30d multicall3 '{"jsonrpc":"2.0","id":1,"method":"eth_getCode","params":["0xcA11bde05977b3631167028862bE2a173976CA11","0x343f523"]}'
run_curl eth_getCode 90d usdc_proxy '{"jsonrpc":"2.0","id":1,"method":"eth_getCode","params":["0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","0x30b67ac"]}'
run_curl eth_getCode 90d block_contract '{"jsonrpc":"2.0","id":1,"method":"eth_getCode","params":["0xee7ae85f2fe2239e27d9c1e23fffe168d63b4055","0x30b67ac"]}'
run_curl eth_getCode 90d multicall3 '{"jsonrpc":"2.0","id":1,"method":"eth_getCode","params":["0xcA11bde05977b3631167028862bE2a173976CA11","0x30b67ac"]}'
run_curl eth_getCode 180d usdc_proxy '{"jsonrpc":"2.0","id":1,"method":"eth_getCode","params":["0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","0x2d051c3"]}'
run_curl eth_getCode 180d block_contract '{"jsonrpc":"2.0","id":1,"method":"eth_getCode","params":["0xee7ae85f2fe2239e27d9c1e23fffe168d63b4055","0x2d051c3"]}'
run_curl eth_getCode 180d multicall3 '{"jsonrpc":"2.0","id":1,"method":"eth_getCode","params":["0xcA11bde05977b3631167028862bE2a173976CA11","0x2d051c3"]}'
run_curl eth_getCode 400d usdc_proxy '{"jsonrpc":"2.0","id":1,"method":"eth_getCode","params":["0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","0x23f48ea"]}'
run_curl eth_getCode 400d block_contract '{"jsonrpc":"2.0","id":1,"method":"eth_getCode","params":["0x54c960a308180f35751e413b123f956a2b0c6dd1","0x23f48ea"]}'
run_curl eth_getCode 400d multicall3 '{"jsonrpc":"2.0","id":1,"method":"eth_getCode","params":["0xcA11bde05977b3631167028862bE2a173976CA11","0x23f48ea"]}'

# --- eth_call ---
run_curl eth_call 30d usdc_total_supply '{"jsonrpc":"2.0","id":1,"method":"eth_call","params":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"},"0x343f523"]}'
run_curl eth_call 30d usdc_balance_of '{"jsonrpc":"2.0","id":1,"method":"eth_call","params":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x70a08231000000000000000000000000cbd8eae56e5d51c82e9b901ff535906077c5ab32"},"0x343f523"]}'
run_curl eth_call 30d usdc_symbol '{"jsonrpc":"2.0","id":1,"method":"eth_call","params":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x95d89b41"},"0x343f523"]}'
run_curl eth_call 30d multicall3_batch '{"jsonrpc":"2.0","id":1,"method":"eth_call","params":[{"to":"0xcA11bde05977b3631167028862bE2a173976CA11","data":"0x82ad56cb0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000a0000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000001e000000000000000000000000000000000000000000000000000000000000002800000000000000000000000000000000000000000000000000000000000000340000000000000000000000000833589fcd6edb6e08f4c7c32d4f71b54bda0291300000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000060000000000000000000000000000000000000000000000000000000000000000418160ddd00000000000000000000000000000000000000000000000000000000000000000000000000000000833589fcd6edb6e08f4c7c32d4f71b54bda02913000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000004313ce56700000000000000000000000000000000000000000000000000000000000000000000000000000000833589fcd6edb6e08f4c7c32d4f71b54bda0291300000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000060000000000000000000000000000000000000000000000000000000000000000495d89b4100000000000000000000000000000000000000000000000000000000000000000000000000000000833589fcd6edb6e08f4c7c32d4f71b54bda0291300000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000060000000000000000000000000000000000000000000000000000000000000002470a08231000000000000000000000000cbd8eae56e5d51c82e9b901ff535906077c5ab3200000000000000000000000000000000000000000000000000000000000000000000000000000000833589fcd6edb6e08f4c7c32d4f71b54bda0291300000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000060000000000000000000000000000000000000000000000000000000000000002470a0823100000000000000000000000018cd7ed13195cdf36f32fc40a9812f6e58c907df00000000000000000000000000000000000000000000000000000000"},"0x343f523"]}'
run_curl eth_call 90d usdc_total_supply '{"jsonrpc":"2.0","id":1,"method":"eth_call","params":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"},"0x30b67ac"]}'
run_curl eth_call 90d usdc_balance_of '{"jsonrpc":"2.0","id":1,"method":"eth_call","params":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x70a082310000000000000000000000003304e22ddaa22bcdc5fca2269b418046ae7b566a"},"0x30b67ac"]}'
run_curl eth_call 90d usdc_symbol '{"jsonrpc":"2.0","id":1,"method":"eth_call","params":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x95d89b41"},"0x30b67ac"]}'
run_curl eth_call 90d multicall3_batch '{"jsonrpc":"2.0","id":1,"method":"eth_call","params":[{"to":"0xcA11bde05977b3631167028862bE2a173976CA11","data":"0x82ad56cb0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000a0000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000001e000000000000000000000000000000000000000000000000000000000000002800000000000000000000000000000000000000000000000000000000000000340000000000000000000000000833589fcd6edb6e08f4c7c32d4f71b54bda0291300000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000060000000000000000000000000000000000000000000000000000000000000000418160ddd00000000000000000000000000000000000000000000000000000000000000000000000000000000833589fcd6edb6e08f4c7c32d4f71b54bda02913000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000004313ce56700000000000000000000000000000000000000000000000000000000000000000000000000000000833589fcd6edb6e08f4c7c32d4f71b54bda0291300000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000060000000000000000000000000000000000000000000000000000000000000000495d89b4100000000000000000000000000000000000000000000000000000000000000000000000000000000833589fcd6edb6e08f4c7c32d4f71b54bda0291300000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000060000000000000000000000000000000000000000000000000000000000000002470a082310000000000000000000000003304e22ddaa22bcdc5fca2269b418046ae7b566a00000000000000000000000000000000000000000000000000000000000000000000000000000000833589fcd6edb6e08f4c7c32d4f71b54bda0291300000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000060000000000000000000000000000000000000000000000000000000000000002470a082310000000000000000000000001f6791653247bf9c8c09598e6b1a1aec3aaec95700000000000000000000000000000000000000000000000000000000"},"0x30b67ac"]}'
run_curl eth_call 180d usdc_total_supply '{"jsonrpc":"2.0","id":1,"method":"eth_call","params":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"},"0x2d051c3"]}'
run_curl eth_call 180d usdc_balance_of '{"jsonrpc":"2.0","id":1,"method":"eth_call","params":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x70a08231000000000000000000000000e1b2fd7fc19f80e6651a7ebc131642b19ac25aeb"},"0x2d051c3"]}'
run_curl eth_call 180d usdc_symbol '{"jsonrpc":"2.0","id":1,"method":"eth_call","params":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x95d89b41"},"0x2d051c3"]}'
run_curl eth_call 180d multicall3_batch '{"jsonrpc":"2.0","id":1,"method":"eth_call","params":[{"to":"0xcA11bde05977b3631167028862bE2a173976CA11","data":"0x82ad56cb0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000a0000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000001e000000000000000000000000000000000000000000000000000000000000002800000000000000000000000000000000000000000000000000000000000000340000000000000000000000000833589fcd6edb6e08f4c7c32d4f71b54bda0291300000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000060000000000000000000000000000000000000000000000000000000000000000418160ddd00000000000000000000000000000000000000000000000000000000000000000000000000000000833589fcd6edb6e08f4c7c32d4f71b54bda02913000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000004313ce56700000000000000000000000000000000000000000000000000000000000000000000000000000000833589fcd6edb6e08f4c7c32d4f71b54bda0291300000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000060000000000000000000000000000000000000000000000000000000000000000495d89b4100000000000000000000000000000000000000000000000000000000000000000000000000000000833589fcd6edb6e08f4c7c32d4f71b54bda0291300000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000060000000000000000000000000000000000000000000000000000000000000002470a08231000000000000000000000000e1b2fd7fc19f80e6651a7ebc131642b19ac25aeb00000000000000000000000000000000000000000000000000000000000000000000000000000000833589fcd6edb6e08f4c7c32d4f71b54bda0291300000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000060000000000000000000000000000000000000000000000000000000000000002470a082310000000000000000000000003304e22ddaa22bcdc5fca2269b418046ae7b566a00000000000000000000000000000000000000000000000000000000"},"0x2d051c3"]}'
run_curl eth_call 400d usdc_total_supply '{"jsonrpc":"2.0","id":1,"method":"eth_call","params":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"},"0x23f48ea"]}'
run_curl eth_call 400d usdc_balance_of '{"jsonrpc":"2.0","id":1,"method":"eth_call","params":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x70a082310000000000000000000000003ed07339609eed989814b3edbf96a1a951a11afe"},"0x23f48ea"]}'
run_curl eth_call 400d usdc_symbol '{"jsonrpc":"2.0","id":1,"method":"eth_call","params":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x95d89b41"},"0x23f48ea"]}'
run_curl eth_call 400d multicall3_batch '{"jsonrpc":"2.0","id":1,"method":"eth_call","params":[{"to":"0xcA11bde05977b3631167028862bE2a173976CA11","data":"0x82ad56cb0000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000000500000000000000000000000000000000000000000000000000000000000000a0000000000000000000000000000000000000000000000000000000000000014000000000000000000000000000000000000000000000000000000000000001e000000000000000000000000000000000000000000000000000000000000002800000000000000000000000000000000000000000000000000000000000000340000000000000000000000000833589fcd6edb6e08f4c7c32d4f71b54bda0291300000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000060000000000000000000000000000000000000000000000000000000000000000418160ddd00000000000000000000000000000000000000000000000000000000000000000000000000000000833589fcd6edb6e08f4c7c32d4f71b54bda02913000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000600000000000000000000000000000000000000000000000000000000000000004313ce56700000000000000000000000000000000000000000000000000000000000000000000000000000000833589fcd6edb6e08f4c7c32d4f71b54bda0291300000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000060000000000000000000000000000000000000000000000000000000000000000495d89b4100000000000000000000000000000000000000000000000000000000000000000000000000000000833589fcd6edb6e08f4c7c32d4f71b54bda0291300000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000060000000000000000000000000000000000000000000000000000000000000002470a082310000000000000000000000003ed07339609eed989814b3edbf96a1a951a11afe00000000000000000000000000000000000000000000000000000000000000000000000000000000833589fcd6edb6e08f4c7c32d4f71b54bda0291300000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000060000000000000000000000000000000000000000000000000000000000000002470a0823100000000000000000000000032b9175ec513aa73164613e573658b3fdde706ec00000000000000000000000000000000000000000000000000000000"},"0x23f48ea"]}'

# --- eth_simulateV1 ---
run_curl eth_simulateV1 30d single_block_1call '{"jsonrpc":"2.0","id":1,"method":"eth_simulateV1","params":[{"blockStateCalls":[{"blockOverrides":{"time":"0x6af08470"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"}]}],"validation":false},"0x343f523"]}'
run_curl eth_simulateV1 30d single_block_3calls '{"jsonrpc":"2.0","id":1,"method":"eth_simulateV1","params":[{"blockStateCalls":[{"blockOverrides":{"time":"0x6af08470"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"},{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x70a08231000000000000000000000000cbd8eae56e5d51c82e9b901ff535906077c5ab32"},{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x313ce567"}]}],"validation":false},"0x343f523"]}'
run_curl eth_simulateV1 30d multi_block_3blocks '{"jsonrpc":"2.0","id":1,"method":"eth_simulateV1","params":[{"blockStateCalls":[{"blockOverrides":{"time":"0x6af08470"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"}]},{"blockOverrides":{"time":"0x6af08472"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x70a08231000000000000000000000000cbd8eae56e5d51c82e9b901ff535906077c5ab32"}]},{"blockOverrides":{"time":"0x6af08474"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x95d89b41"}]}],"validation":false},"0x343f523"]}'
run_curl eth_simulateV1 90d single_block_1call '{"jsonrpc":"2.0","id":1,"method":"eth_simulateV1","params":[{"blockStateCalls":[{"blockOverrides":{"time":"0x6aa12c3d"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"}]}],"validation":false},"0x30b67ac"]}'
run_curl eth_simulateV1 90d single_block_3calls '{"jsonrpc":"2.0","id":1,"method":"eth_simulateV1","params":[{"blockStateCalls":[{"blockOverrides":{"time":"0x6aa12c3d"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"},{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x70a082310000000000000000000000003304e22ddaa22bcdc5fca2269b418046ae7b566a"},{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x313ce567"}]}],"validation":false},"0x30b67ac"]}'
run_curl eth_simulateV1 90d multi_block_3blocks '{"jsonrpc":"2.0","id":1,"method":"eth_simulateV1","params":[{"blockStateCalls":[{"blockOverrides":{"time":"0x6aa12c3d"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"}]},{"blockOverrides":{"time":"0x6aa12c3f"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x70a082310000000000000000000000003304e22ddaa22bcdc5fca2269b418046ae7b566a"}]},{"blockOverrides":{"time":"0x6aa12c41"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x95d89b41"}]}],"validation":false},"0x30b67ac"]}'
run_curl eth_simulateV1 180d single_block_1call '{"jsonrpc":"2.0","id":1,"method":"eth_simulateV1","params":[{"blockStateCalls":[{"blockOverrides":{"time":"0x6a2b006b"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"}]}],"validation":false},"0x2d051c3"]}'
run_curl eth_simulateV1 180d single_block_3calls '{"jsonrpc":"2.0","id":1,"method":"eth_simulateV1","params":[{"blockStateCalls":[{"blockOverrides":{"time":"0x6a2b006b"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"},{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x70a08231000000000000000000000000e1b2fd7fc19f80e6651a7ebc131642b19ac25aeb"},{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x313ce567"}]}],"validation":false},"0x2d051c3"]}'
run_curl eth_simulateV1 180d multi_block_3blocks '{"jsonrpc":"2.0","id":1,"method":"eth_simulateV1","params":[{"blockStateCalls":[{"blockOverrides":{"time":"0x6a2b006b"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"}]},{"blockOverrides":{"time":"0x6a2b006d"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x70a08231000000000000000000000000e1b2fd7fc19f80e6651a7ebc131642b19ac25aeb"}]},{"blockOverrides":{"time":"0x6a2b006f"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x95d89b41"}]}],"validation":false},"0x2d051c3"]}'
run_curl eth_simulateV1 400d single_block_1call '{"jsonrpc":"2.0","id":1,"method":"eth_simulateV1","params":[{"blockStateCalls":[{"blockOverrides":{"time":"0x6908eeb9"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"}]}],"validation":false},"0x23f48ea"]}'
run_curl eth_simulateV1 400d single_block_3calls '{"jsonrpc":"2.0","id":1,"method":"eth_simulateV1","params":[{"blockStateCalls":[{"blockOverrides":{"time":"0x6908eeb9"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"},{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x70a082310000000000000000000000003ed07339609eed989814b3edbf96a1a951a11afe"},{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x313ce567"}]}],"validation":false},"0x23f48ea"]}'
run_curl eth_simulateV1 400d multi_block_3blocks '{"jsonrpc":"2.0","id":1,"method":"eth_simulateV1","params":[{"blockStateCalls":[{"blockOverrides":{"time":"0x6908eeb9"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x18160ddd"}]},{"blockOverrides":{"time":"0x6908eebb"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x70a082310000000000000000000000003ed07339609eed989814b3edbf96a1a951a11afe"}]},{"blockOverrides":{"time":"0x6908eebd"},"calls":[{"to":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","data":"0x95d89b41"}]}],"validation":false},"0x23f48ea"]}'

# --- eth_getTransactionByHash ---
run_curl eth_getTransactionByHash 30d default_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByHash","params":["0x3a9bd5146e16b0d1591ce8663c3c35c50fcb3d44c1f933ac1b0e74e44df57efb"]}'
run_curl eth_getTransactionByHash 30d high_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByHash","params":["0x39eccc4ce07f4ac34530a274df881195a20d1d66d47b964638d4774c2ca97c94"]}'
run_curl eth_getTransactionByHash 30d low_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByHash","params":["0x02ec28c1e885f2c3df743da9192d9c7bcac1589c86f7c04bc746befe6e6e8ed6"]}'
run_curl eth_getTransactionByHash 90d default_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByHash","params":["0xd639641a99c70dad6eea3455ddd62f4ce853c0f1399c5f2bb88d8b3e2cb77236"]}'
run_curl eth_getTransactionByHash 90d high_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByHash","params":["0x6603005be84216f52021987e985e62287c475ad7701031164f0a1749a0685ba2"]}'
run_curl eth_getTransactionByHash 90d low_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByHash","params":["0x35632204feb68b894a79a6c20cc95ecbb3c75ee4f829f78f8ae4da68257f7be2"]}'
run_curl eth_getTransactionByHash 180d default_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByHash","params":["0x23edfcab689a3e6c28f446be7ac295103b9ca5ea614bd9e9e53fe650e46d2313"]}'
run_curl eth_getTransactionByHash 180d high_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByHash","params":["0xccaaa6eb2286d2714f6351ecce4a1436e0b84daf32375f2df2e9ddbc2492f2ee"]}'
run_curl eth_getTransactionByHash 180d low_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByHash","params":["0xb65f38924711c6a11b92670930a474bcbaf11d89d3caac14f79ed2bebbed2f3b"]}'
run_curl eth_getTransactionByHash 400d default_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByHash","params":["0xd1868f2d68f80406799f2b8347bd61f926df87d617549e822dd12b9d2be9623a"]}'
run_curl eth_getTransactionByHash 400d high_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByHash","params":["0x91066fa2b5320b87ec1a818debc1f6fec7de0a3fb3239cfcd9978cc194c85256"]}'
run_curl eth_getTransactionByHash 400d low_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByHash","params":["0x0cc0cbfd6ac77dce1d1d8aea0c9a71fccfde3b5f7538282961eaf6b530b2b709"]}'

# --- eth_getTransactionByBlockHashAndIndex ---
run_curl eth_getTransactionByBlockHashAndIndex 30d default_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockHashAndIndex","params":["0xcb213b0479f0db22520c656bca5e1d5938c960cdc18b6e4e65db58da142c5f60","0x2"]}'
run_curl eth_getTransactionByBlockHashAndIndex 30d high_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockHashAndIndex","params":["0xcb213b0479f0db22520c656bca5e1d5938c960cdc18b6e4e65db58da142c5f60","0x5"]}'
run_curl eth_getTransactionByBlockHashAndIndex 30d low_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockHashAndIndex","params":["0xcb213b0479f0db22520c656bca5e1d5938c960cdc18b6e4e65db58da142c5f60","0x8"]}'
run_curl eth_getTransactionByBlockHashAndIndex 90d default_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockHashAndIndex","params":["0x3cb35de93a2b21ed06b17302575bb7ffc415d42ef96e8dd938dbb2a9b3ad64db","0x2"]}'
run_curl eth_getTransactionByBlockHashAndIndex 90d high_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockHashAndIndex","params":["0x3cb35de93a2b21ed06b17302575bb7ffc415d42ef96e8dd938dbb2a9b3ad64db","0xc5"]}'
run_curl eth_getTransactionByBlockHashAndIndex 90d low_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockHashAndIndex","params":["0x3cb35de93a2b21ed06b17302575bb7ffc415d42ef96e8dd938dbb2a9b3ad64db","0x1"]}'
run_curl eth_getTransactionByBlockHashAndIndex 180d default_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockHashAndIndex","params":["0x81cbef2cd5cb5625072a5d4d102232164957378daf8288b6f9d3cbbdef3b562c","0x1"]}'
run_curl eth_getTransactionByBlockHashAndIndex 180d high_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockHashAndIndex","params":["0x81cbef2cd5cb5625072a5d4d102232164957378daf8288b6f9d3cbbdef3b562c","0xba"]}'
run_curl eth_getTransactionByBlockHashAndIndex 180d low_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockHashAndIndex","params":["0x81cbef2cd5cb5625072a5d4d102232164957378daf8288b6f9d3cbbdef3b562c","0x17"]}'
run_curl eth_getTransactionByBlockHashAndIndex 400d default_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockHashAndIndex","params":["0xee87f75afc14a8cea2886313ecd6d885c19f57d7af0065f7104a9e303750a210","0x1"]}'
run_curl eth_getTransactionByBlockHashAndIndex 400d high_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockHashAndIndex","params":["0xee87f75afc14a8cea2886313ecd6d885c19f57d7af0065f7104a9e303750a210","0x1f"]}'
run_curl eth_getTransactionByBlockHashAndIndex 400d low_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockHashAndIndex","params":["0xee87f75afc14a8cea2886313ecd6d885c19f57d7af0065f7104a9e303750a210","0x20"]}'

# --- eth_getTransactionByBlockNumberAndIndex ---
run_curl eth_getTransactionByBlockNumberAndIndex 30d default_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockNumberAndIndex","params":["0x343f523","0x2"]}'
run_curl eth_getTransactionByBlockNumberAndIndex 30d high_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockNumberAndIndex","params":["0x343f523","0x5"]}'
run_curl eth_getTransactionByBlockNumberAndIndex 30d low_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockNumberAndIndex","params":["0x343f523","0x8"]}'
run_curl eth_getTransactionByBlockNumberAndIndex 90d default_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockNumberAndIndex","params":["0x30b67ac","0x2"]}'
run_curl eth_getTransactionByBlockNumberAndIndex 90d high_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockNumberAndIndex","params":["0x30b67ac","0xc5"]}'
run_curl eth_getTransactionByBlockNumberAndIndex 90d low_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockNumberAndIndex","params":["0x30b67ac","0x1"]}'
run_curl eth_getTransactionByBlockNumberAndIndex 180d default_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockNumberAndIndex","params":["0x2d051c3","0x1"]}'
run_curl eth_getTransactionByBlockNumberAndIndex 180d high_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockNumberAndIndex","params":["0x2d051c3","0xba"]}'
run_curl eth_getTransactionByBlockNumberAndIndex 180d low_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockNumberAndIndex","params":["0x2d051c3","0x17"]}'
run_curl eth_getTransactionByBlockNumberAndIndex 400d default_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockNumberAndIndex","params":["0x23f48ea","0x1"]}'
run_curl eth_getTransactionByBlockNumberAndIndex 400d high_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockNumberAndIndex","params":["0x23f48ea","0x1f"]}'
run_curl eth_getTransactionByBlockNumberAndIndex 400d low_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionByBlockNumberAndIndex","params":["0x23f48ea","0x20"]}'

# --- eth_getTransactionReceipt ---
run_curl eth_getTransactionReceipt 30d default_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionReceipt","params":["0x3a9bd5146e16b0d1591ce8663c3c35c50fcb3d44c1f933ac1b0e74e44df57efb"]}'
run_curl eth_getTransactionReceipt 30d high_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionReceipt","params":["0x39eccc4ce07f4ac34530a274df881195a20d1d66d47b964638d4774c2ca97c94"]}'
run_curl eth_getTransactionReceipt 30d low_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionReceipt","params":["0x02ec28c1e885f2c3df743da9192d9c7bcac1589c86f7c04bc746befe6e6e8ed6"]}'
run_curl eth_getTransactionReceipt 90d default_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionReceipt","params":["0xd639641a99c70dad6eea3455ddd62f4ce853c0f1399c5f2bb88d8b3e2cb77236"]}'
run_curl eth_getTransactionReceipt 90d high_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionReceipt","params":["0x6603005be84216f52021987e985e62287c475ad7701031164f0a1749a0685ba2"]}'
run_curl eth_getTransactionReceipt 90d low_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionReceipt","params":["0x35632204feb68b894a79a6c20cc95ecbb3c75ee4f829f78f8ae4da68257f7be2"]}'
run_curl eth_getTransactionReceipt 180d default_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionReceipt","params":["0x23edfcab689a3e6c28f446be7ac295103b9ca5ea614bd9e9e53fe650e46d2313"]}'
run_curl eth_getTransactionReceipt 180d high_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionReceipt","params":["0xccaaa6eb2286d2714f6351ecce4a1436e0b84daf32375f2df2e9ddbc2492f2ee"]}'
run_curl eth_getTransactionReceipt 180d low_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionReceipt","params":["0xb65f38924711c6a11b92670930a474bcbaf11d89d3caac14f79ed2bebbed2f3b"]}'
run_curl eth_getTransactionReceipt 400d default_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionReceipt","params":["0xd1868f2d68f80406799f2b8347bd61f926df87d617549e822dd12b9d2be9623a"]}'
run_curl eth_getTransactionReceipt 400d high_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionReceipt","params":["0x91066fa2b5320b87ec1a818debc1f6fec7de0a3fb3239cfcd9978cc194c85256"]}'
run_curl eth_getTransactionReceipt 400d low_gas_tx '{"jsonrpc":"2.0","id":1,"method":"eth_getTransactionReceipt","params":["0x0cc0cbfd6ac77dce1d1d8aea0c9a71fccfde3b5f7538282961eaf6b530b2b709"]}'

# --- eth_getLogs ---
run_curl eth_getLogs 30d range_1_addr '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x343f523","toBlock":"0x343f523","address":"0x2fb5264bfc51f612f824f369869348db87927b24"}]}'
run_curl eth_getLogs 30d range_10_addr '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x343f523","toBlock":"0x343f52c","address":"0x2fb5264bfc51f612f824f369869348db87927b24"}]}'
run_curl eth_getLogs 30d range_25_addr_topic '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x343f523","toBlock":"0x343f53b","address":"0x2fb5264bfc51f612f824f369869348db87927b24","topics":["0x81b3d17879f50f75656c1abbaa17b9e3f8476269565cf5e324f6ce031694328c"]}]}'
run_curl eth_getLogs 30d range_20_usdc_transfer '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x343f523","toBlock":"0x343f536","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"]}]}'
run_curl eth_getLogs 30d range_200_usdc_approval '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x343f523","toBlock":"0x343f5ea","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","topics":["0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925"]}]}'
run_curl eth_getLogs 30d range_5_unfiltered '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x343f523","toBlock":"0x343f527"}]}'
run_curl eth_getLogs 90d range_1_addr '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x30b67ac","toBlock":"0x30b67ac","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913"}]}'
run_curl eth_getLogs 90d range_10_addr '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x30b67ac","toBlock":"0x30b67b5","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913"}]}'
run_curl eth_getLogs 90d range_25_addr_topic '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x30b67ac","toBlock":"0x30b67c4","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"]}]}'
run_curl eth_getLogs 90d range_20_usdc_transfer '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x30b67ac","toBlock":"0x30b67bf","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"]}]}'
run_curl eth_getLogs 90d range_200_usdc_approval '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x30b67ac","toBlock":"0x30b6873","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","topics":["0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925"]}]}'
run_curl eth_getLogs 90d range_5_unfiltered '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x30b67ac","toBlock":"0x30b67b0"}]}'
run_curl eth_getLogs 180d range_1_addr '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x2d051c3","toBlock":"0x2d051c3","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913"}]}'
run_curl eth_getLogs 180d range_10_addr '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x2d051c3","toBlock":"0x2d051cc","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913"}]}'
run_curl eth_getLogs 180d range_25_addr_topic '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x2d051c3","toBlock":"0x2d051db","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"]}]}'
run_curl eth_getLogs 180d range_20_usdc_transfer '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x2d051c3","toBlock":"0x2d051d6","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"]}]}'
run_curl eth_getLogs 180d range_200_usdc_approval '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x2d051c3","toBlock":"0x2d0528a","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","topics":["0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925"]}]}'
run_curl eth_getLogs 180d range_5_unfiltered '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x2d051c3","toBlock":"0x2d051c7"}]}'
run_curl eth_getLogs 400d range_1_addr '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x23f48ea","toBlock":"0x23f48ea","address":"0x4200000000000000000000000000000000000006"}]}'
run_curl eth_getLogs 400d range_10_addr '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x23f48ea","toBlock":"0x23f48f3","address":"0x4200000000000000000000000000000000000006"}]}'
run_curl eth_getLogs 400d range_25_addr_topic '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x23f48ea","toBlock":"0x23f4902","address":"0x4200000000000000000000000000000000000006","topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"]}]}'
run_curl eth_getLogs 400d range_20_usdc_transfer '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x23f48ea","toBlock":"0x23f48fd","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"]}]}'
run_curl eth_getLogs 400d range_200_usdc_approval '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x23f48ea","toBlock":"0x23f49b1","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","topics":["0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925"]}]}'
run_curl eth_getLogs 400d range_5_unfiltered '{"jsonrpc":"2.0","id":1,"method":"eth_getLogs","params":[{"fromBlock":"0x23f48ea","toBlock":"0x23f48ee"}]}'

# --- eth_getFilterLogs ---
run_curl_filter_logs 30d range_1_addr '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x343f523","toBlock":"0x343f523","address":"0x2fb5264bfc51f612f824f369869348db87927b24"}]}'
run_curl_filter_logs 30d range_10_addr '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x343f523","toBlock":"0x343f52c","address":"0x2fb5264bfc51f612f824f369869348db87927b24"}]}'
run_curl_filter_logs 30d range_25_addr_topic '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x343f523","toBlock":"0x343f53b","address":"0x2fb5264bfc51f612f824f369869348db87927b24","topics":["0x81b3d17879f50f75656c1abbaa17b9e3f8476269565cf5e324f6ce031694328c"]}]}'
run_curl_filter_logs 30d range_20_usdc_transfer '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x343f523","toBlock":"0x343f536","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"]}]}'
run_curl_filter_logs 30d range_200_usdc_approval '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x343f523","toBlock":"0x343f5ea","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","topics":["0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925"]}]}'
run_curl_filter_logs 30d range_5_unfiltered '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x343f523","toBlock":"0x343f527"}]}'
run_curl_filter_logs 90d range_1_addr '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x30b67ac","toBlock":"0x30b67ac","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913"}]}'
run_curl_filter_logs 90d range_10_addr '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x30b67ac","toBlock":"0x30b67b5","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913"}]}'
run_curl_filter_logs 90d range_25_addr_topic '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x30b67ac","toBlock":"0x30b67c4","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"]}]}'
run_curl_filter_logs 90d range_20_usdc_transfer '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x30b67ac","toBlock":"0x30b67bf","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"]}]}'
run_curl_filter_logs 90d range_200_usdc_approval '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x30b67ac","toBlock":"0x30b6873","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","topics":["0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925"]}]}'
run_curl_filter_logs 90d range_5_unfiltered '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x30b67ac","toBlock":"0x30b67b0"}]}'
run_curl_filter_logs 180d range_1_addr '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x2d051c3","toBlock":"0x2d051c3","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913"}]}'
run_curl_filter_logs 180d range_10_addr '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x2d051c3","toBlock":"0x2d051cc","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913"}]}'
run_curl_filter_logs 180d range_25_addr_topic '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x2d051c3","toBlock":"0x2d051db","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"]}]}'
run_curl_filter_logs 180d range_20_usdc_transfer '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x2d051c3","toBlock":"0x2d051d6","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"]}]}'
run_curl_filter_logs 180d range_200_usdc_approval '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x2d051c3","toBlock":"0x2d0528a","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","topics":["0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925"]}]}'
run_curl_filter_logs 180d range_5_unfiltered '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x2d051c3","toBlock":"0x2d051c7"}]}'
run_curl_filter_logs 400d range_1_addr '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x23f48ea","toBlock":"0x23f48ea","address":"0x4200000000000000000000000000000000000006"}]}'
run_curl_filter_logs 400d range_10_addr '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x23f48ea","toBlock":"0x23f48f3","address":"0x4200000000000000000000000000000000000006"}]}'
run_curl_filter_logs 400d range_25_addr_topic '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x23f48ea","toBlock":"0x23f4902","address":"0x4200000000000000000000000000000000000006","topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"]}]}'
run_curl_filter_logs 400d range_20_usdc_transfer '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x23f48ea","toBlock":"0x23f48fd","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"]}]}'
run_curl_filter_logs 400d range_200_usdc_approval '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x23f48ea","toBlock":"0x23f49b1","address":"0x833589fcd6edb6e08f4c7c32d4f71b54bda02913","topics":["0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925"]}]}'
run_curl_filter_logs 400d range_5_unfiltered '{"jsonrpc":"2.0","id":1,"method":"eth_newFilter","params":[{"fromBlock":"0x23f48ea","toBlock":"0x23f48ee"}]}'

# --- debug_traceTransaction ---
run_curl debug_traceTransaction 30d callTracer_low_gas '{"jsonrpc":"2.0","id":1,"method":"debug_traceTransaction","params":["0x02ec28c1e885f2c3df743da9192d9c7bcac1589c86f7c04bc746befe6e6e8ed6",{"tracer":"callTracer"}]}'
run_curl debug_traceTransaction 30d callTracer_high_gas '{"jsonrpc":"2.0","id":1,"method":"debug_traceTransaction","params":["0x39eccc4ce07f4ac34530a274df881195a20d1d66d47b964638d4774c2ca97c94",{"tracer":"callTracer"}]}'
run_curl debug_traceTransaction 30d callTracer_top_only '{"jsonrpc":"2.0","id":1,"method":"debug_traceTransaction","params":["0x39eccc4ce07f4ac34530a274df881195a20d1d66d47b964638d4774c2ca97c94",{"tracer":"callTracer","tracerConfig":{"onlyTopCall":true}}]}'
run_curl debug_traceTransaction 30d prestateTracer '{"jsonrpc":"2.0","id":1,"method":"debug_traceTransaction","params":["0x3a9bd5146e16b0d1591ce8663c3c35c50fcb3d44c1f933ac1b0e74e44df57efb",{"tracer":"prestateTracer"}]}'
run_curl debug_traceTransaction 90d callTracer_low_gas '{"jsonrpc":"2.0","id":1,"method":"debug_traceTransaction","params":["0x35632204feb68b894a79a6c20cc95ecbb3c75ee4f829f78f8ae4da68257f7be2",{"tracer":"callTracer"}]}'
run_curl debug_traceTransaction 90d callTracer_high_gas '{"jsonrpc":"2.0","id":1,"method":"debug_traceTransaction","params":["0x6603005be84216f52021987e985e62287c475ad7701031164f0a1749a0685ba2",{"tracer":"callTracer"}]}'
run_curl debug_traceTransaction 90d callTracer_top_only '{"jsonrpc":"2.0","id":1,"method":"debug_traceTransaction","params":["0x6603005be84216f52021987e985e62287c475ad7701031164f0a1749a0685ba2",{"tracer":"callTracer","tracerConfig":{"onlyTopCall":true}}]}'
run_curl debug_traceTransaction 90d prestateTracer '{"jsonrpc":"2.0","id":1,"method":"debug_traceTransaction","params":["0xd639641a99c70dad6eea3455ddd62f4ce853c0f1399c5f2bb88d8b3e2cb77236",{"tracer":"prestateTracer"}]}'
run_curl debug_traceTransaction 180d callTracer_low_gas '{"jsonrpc":"2.0","id":1,"method":"debug_traceTransaction","params":["0xb65f38924711c6a11b92670930a474bcbaf11d89d3caac14f79ed2bebbed2f3b",{"tracer":"callTracer"}]}'
run_curl debug_traceTransaction 180d callTracer_high_gas '{"jsonrpc":"2.0","id":1,"method":"debug_traceTransaction","params":["0xccaaa6eb2286d2714f6351ecce4a1436e0b84daf32375f2df2e9ddbc2492f2ee",{"tracer":"callTracer"}]}'
run_curl debug_traceTransaction 180d callTracer_top_only '{"jsonrpc":"2.0","id":1,"method":"debug_traceTransaction","params":["0xccaaa6eb2286d2714f6351ecce4a1436e0b84daf32375f2df2e9ddbc2492f2ee",{"tracer":"callTracer","tracerConfig":{"onlyTopCall":true}}]}'
run_curl debug_traceTransaction 180d prestateTracer '{"jsonrpc":"2.0","id":1,"method":"debug_traceTransaction","params":["0x23edfcab689a3e6c28f446be7ac295103b9ca5ea614bd9e9e53fe650e46d2313",{"tracer":"prestateTracer"}]}'
run_curl debug_traceTransaction 400d callTracer_low_gas '{"jsonrpc":"2.0","id":1,"method":"debug_traceTransaction","params":["0x0cc0cbfd6ac77dce1d1d8aea0c9a71fccfde3b5f7538282961eaf6b530b2b709",{"tracer":"callTracer"}]}'
run_curl debug_traceTransaction 400d callTracer_high_gas '{"jsonrpc":"2.0","id":1,"method":"debug_traceTransaction","params":["0x91066fa2b5320b87ec1a818debc1f6fec7de0a3fb3239cfcd9978cc194c85256",{"tracer":"callTracer"}]}'
run_curl debug_traceTransaction 400d callTracer_top_only '{"jsonrpc":"2.0","id":1,"method":"debug_traceTransaction","params":["0x91066fa2b5320b87ec1a818debc1f6fec7de0a3fb3239cfcd9978cc194c85256",{"tracer":"callTracer","tracerConfig":{"onlyTopCall":true}}]}'
run_curl debug_traceTransaction 400d prestateTracer '{"jsonrpc":"2.0","id":1,"method":"debug_traceTransaction","params":["0xd1868f2d68f80406799f2b8347bd61f926df87d617549e822dd12b9d2be9623a",{"tracer":"prestateTracer"}]}'

# --- debug_traceBlockByNumber ---
run_curl debug_traceBlockByNumber 30d callTracer '{"jsonrpc":"2.0","id":1,"method":"debug_traceBlockByNumber","params":["0x343f523",{"tracer":"callTracer"}]}'
run_curl debug_traceBlockByNumber 30d callTracer_top_only '{"jsonrpc":"2.0","id":1,"method":"debug_traceBlockByNumber","params":["0x343f523",{"tracer":"callTracer","tracerConfig":{"onlyTopCall":true}}]}'
run_curl debug_traceBlockByNumber 30d prestateTracer '{"jsonrpc":"2.0","id":1,"method":"debug_traceBlockByNumber","params":["0x343f523",{"tracer":"prestateTracer"}]}'
run_curl debug_traceBlockByNumber 90d callTracer '{"jsonrpc":"2.0","id":1,"method":"debug_traceBlockByNumber","params":["0x30b67ac",{"tracer":"callTracer"}]}'
run_curl debug_traceBlockByNumber 90d callTracer_top_only '{"jsonrpc":"2.0","id":1,"method":"debug_traceBlockByNumber","params":["0x30b67ac",{"tracer":"callTracer","tracerConfig":{"onlyTopCall":true}}]}'
run_curl debug_traceBlockByNumber 90d prestateTracer '{"jsonrpc":"2.0","id":1,"method":"debug_traceBlockByNumber","params":["0x30b67ac",{"tracer":"prestateTracer"}]}'
run_curl debug_traceBlockByNumber 180d callTracer '{"jsonrpc":"2.0","id":1,"method":"debug_traceBlockByNumber","params":["0x2d051c3",{"tracer":"callTracer"}]}'
run_curl debug_traceBlockByNumber 180d callTracer_top_only '{"jsonrpc":"2.0","id":1,"method":"debug_traceBlockByNumber","params":["0x2d051c3",{"tracer":"callTracer","tracerConfig":{"onlyTopCall":true}}]}'
run_curl debug_traceBlockByNumber 180d prestateTracer '{"jsonrpc":"2.0","id":1,"method":"debug_traceBlockByNumber","params":["0x2d051c3",{"tracer":"prestateTracer"}]}'
run_curl debug_traceBlockByNumber 400d callTracer '{"jsonrpc":"2.0","id":1,"method":"debug_traceBlockByNumber","params":["0x23f48ea",{"tracer":"callTracer"}]}'
run_curl debug_traceBlockByNumber 400d callTracer_top_only '{"jsonrpc":"2.0","id":1,"method":"debug_traceBlockByNumber","params":["0x23f48ea",{"tracer":"callTracer","tracerConfig":{"onlyTopCall":true}}]}'
run_curl debug_traceBlockByNumber 400d prestateTracer '{"jsonrpc":"2.0","id":1,"method":"debug_traceBlockByNumber","params":["0x23f48ea",{"tracer":"prestateTracer"}]}'

# --- trace_block ---
run_curl trace_block 30d default '{"jsonrpc":"2.0","id":1,"method":"trace_block","params":["0x343f523"]}'
run_curl trace_block 90d default '{"jsonrpc":"2.0","id":1,"method":"trace_block","params":["0x30b67ac"]}'
run_curl trace_block 180d default '{"jsonrpc":"2.0","id":1,"method":"trace_block","params":["0x2d051c3"]}'
run_curl trace_block 400d default '{"jsonrpc":"2.0","id":1,"method":"trace_block","params":["0x23f48ea"]}'
