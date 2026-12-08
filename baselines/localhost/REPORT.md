# Base Read RPC Baseline Report (`localhost`)

## Run Metadata

- **Captured (UTC)**: `2026-12-08T15:43:59Z`
- **Captured (EST)**: `2026-12-08T10:43:59-05:00`
- **Fixture SHA-256**: `49a72405cdeca3a1`
- **Samples per (method, age) bucket**: `1000`
- **Max RPS**: `250.0` (concurrency: `16`)
- **HTTP version**: `HTTP/1.1`

## Latency Summary by Method (ms)

| Method | n_ok | err% | min | p50 | p90 | p95 | p99 | p999 | max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `eth_feeHistory` | 4000 | 0.0% | 2.7 | 75.6 | 272.4 | 291.6 | 334.6 | 381.7 | 403.1 |
| `eth_getBlockByHash` | 4000 | 0.0% | 0.8 | 2.1 | 10.1 | 17.7 | 32.2 | 54.4 | 77.3 |
| `eth_getBlockByNumber` | 4000 | 0.0% | 0.8 | 1.7 | 6.2 | 9.8 | 23.2 | 50.7 | 92.0 |
| `eth_getBlockReceipts` | 4000 | 0.0% | 0.9 | 186.8 | 292.9 | 340.2 | 452.3 | 630.5 | 681.5 |
| `eth_getBlockTransactionCountByHash` | 4000 | 0.0% | 0.7 | 1.2 | 1.4 | 1.4 | 1.8 | 8.4 | 13.9 |
| `eth_getBlockTransactionCountByNumber` | 4000 | 0.0% | 0.8 | 1.2 | 1.4 | 1.5 | 2.7 | 9.2 | 24.1 |
| `eth_getBalance` | 4000 | 0.0% | 0.9 | 1.6 | 2.2 | 3.1 | 4.7 | 5.6 | 13.7 |
| `eth_getStorageAt` | 4000 | 0.0% | 0.9 | 1.6 | 1.8 | 2.1 | 2.8 | 4.6 | 5.3 |
| `eth_getTransactionCount` | 4000 | 0.0% | 0.9 | 1.6 | 1.8 | 1.9 | 2.7 | 6.1 | 11.6 |
| `eth_getCode` | 4000 | 0.0% | 0.9 | 1.6 | 1.8 | 2.0 | 2.6 | 11.7 | 20.7 |
| `eth_call` | 4000 | 0.0% | 1.3 | 2.6 | 7.2 | 12.1 | 78.9 | 290.4 | 575.9 |
| `eth_simulateV1` | 4000 | 0.0% | 1.4 | 2.2 | 3.5 | 4.5 | 6.0 | 11.7 | 22.1 |
| `eth_getTransactionByHash` | 4000 | 0.0% | 1.1 | 1.7 | 2.5 | 2.7 | 3.2 | 5.6 | 21.7 |
| `eth_getTransactionByBlockHashAndIndex` | 4000 | 0.0% | 0.7 | 1.2 | 1.4 | 1.5 | 1.9 | 7.6 | 23.3 |
| `eth_getTransactionByBlockNumberAndIndex` | 4000 | 0.0% | 0.7 | 1.2 | 1.4 | 1.5 | 2.1 | 7.9 | 13.8 |
| `eth_getTransactionReceipt` | 4000 | 0.0% | 1.0 | 1.7 | 2.6 | 3.0 | 5.7 | 10.6 | 26.9 |
| `eth_getLogs` | 4000 | 0.0% | 1.2 | 106.6 | 399.5 | 464.0 | 585.0 | 849.3 | 952.0 |
| `eth_getFilterLogs` | 4000 | 0.0% | 1.0 | 69.6 | 251.9 | 291.9 | 364.5 | 488.8 | 605.6 |
| `debug_traceTransaction` | 4000 | 0.0% | 2.4 | 59.3 | 626.3 | 886.0 | 1747.7 | 3154.9 | 5973.8 |
| `debug_traceBlockByNumber` | 3993 | 0.2% | 12.2 | 781.7 | 2987.8 | 3974.8 | 5458.2 | 7664.4 | 11530.4 |
| `trace_block` | 4000 | 0.0% | 8.2 | 905.0 | 1366.5 | 1561.2 | 2025.8 | 3152.4 | 3389.7 |

## Latency by Historical Age (p50 / p95 / p999 ms)

| Method | 30d | 90d | 180d | 400d |
| --- | --- | --- | --- | --- |
| `eth_feeHistory` | 60.5 / 275.1 / 393.4 | 94.1 / 293.8 / 372.5 | 92.1 / 285.5 / 381.7 | 117.5 / 299.8 / 365.3 |
| `eth_getBlockByHash` | 1.5 / 3.0 / 5.0 | 2.2 / 8.0 / 18.8 | 2.2 / 6.5 / 13.1 | 7.0 / 31.0 / 59.5 |
| `eth_getBlockByNumber` | 1.3 / 1.7 / 5.8 | 2.0 / 6.3 / 11.9 | 2.0 / 5.3 / 14.2 | 3.3 / 21.7 / 56.3 |
| `eth_getBlockReceipts` | 1.4 / 2.1 / 4.9 | 205.6 / 339.7 / 630.5 | 203.4 / 340.8 / 474.2 | 228.3 / 421.4 / 655.1 |
| `eth_getBlockTransactionCountByHash` | 1.4 / 1.5 / 9.0 | 1.2 / 1.5 / 9.7 | 1.2 / 1.4 / 3.5 | 1.2 / 1.3 / 2.7 |
| `eth_getBlockTransactionCountByNumber` | 1.2 / 1.5 / 8.3 | 1.3 / 1.5 / 16.2 | 1.2 / 1.5 / 5.6 | 1.2 / 1.5 / 4.2 |
| `eth_getBalance` | 1.6 / 2.5 / 5.3 | 1.6 / 3.2 / 5.5 | 1.6 / 3.1 / 5.2 | 1.6 / 3.5 / 9.5 |
| `eth_getStorageAt` | 1.6 / 2.3 / 4.8 | 1.6 / 1.9 / 4.5 | 1.6 / 2.0 / 4.5 | 1.6 / 2.0 / 4.0 |
| `eth_getTransactionCount` | 1.6 / 1.9 / 7.1 | 1.6 / 2.0 / 3.5 | 1.6 / 1.9 / 4.7 | 1.6 / 1.9 / 6.9 |
| `eth_getCode` | 1.6 / 1.9 / 11.7 | 1.6 / 2.0 / 15.5 | 1.5 / 2.0 / 5.6 | 1.6 / 1.9 / 3.1 |
| `eth_call` | 2.5 / 7.0 / 39.1 | 2.4 / 8.9 / 104.8 | 2.8 / 14.1 / 333.2 | 2.9 / 33.4 / 290.7 |
| `eth_simulateV1` | 2.2 / 4.7 / 7.5 | 2.2 / 4.7 / 7.4 | 2.2 / 4.3 / 11.7 | 2.1 / 4.1 / 11.8 |
| `eth_getTransactionByHash` | 1.8 / 2.6 / 6.2 | 1.6 / 2.7 / 4.2 | 1.7 / 2.7 / 5.6 | 1.7 / 2.6 / 3.9 |
| `eth_getTransactionByBlockHashAndIndex` | 1.2 / 1.4 / 5.3 | 1.2 / 1.4 / 11.6 | 1.2 / 1.6 / 2.8 | 1.2 / 1.5 / 2.4 |
| `eth_getTransactionByBlockNumberAndIndex` | 1.2 / 1.4 / 6.4 | 1.2 / 1.5 / 10.4 | 1.2 / 1.5 / 2.9 | 1.2 / 1.5 / 7.9 |
| `eth_getTransactionReceipt` | 1.7 / 2.4 / 3.3 | 1.8 / 3.0 / 14.0 | 1.7 / 3.3 / 9.6 | 1.8 / 3.6 / 10.3 |
| `eth_getLogs` | 4.9 / 43.1 / 67.7 | 158.2 / 516.2 / 889.4 | 187.8 / 422.9 / 665.6 | 191.7 / 513.4 / 848.6 |
| `eth_getFilterLogs` | 4.0 / 37.0 / 67.2 | 109.5 / 319.3 / 587.2 | 119.2 / 263.3 / 393.6 | 136.9 / 312.3 / 478.1 |
| `debug_traceTransaction` | 21.6 / 77.2 / 222.8 | 224.9 / 913.9 / 2769.6 | 138.5 / 971.4 / 1761.9 | 242.6 / 1301.2 / 4733.8 |
| `debug_traceBlockByNumber` | 65.9 / 149.6 / 258.2 | 911.6 / 3962.0 / 10698.5 | 877.7 / 2837.7 / 5250.9 | 1165.0 / 5067.3 / 7664.4 |
| `trace_block` | 60.0 / 138.4 / 215.2 | 1047.9 / 1737.2 / 2681.7 | 906.4 / 1292.2 / 1515.4 | 1108.6 / 1868.2 / 3207.4 |

## Latency by Method & Query Variant (ms)

| Method | Variant | n_ok | err% | p50 | p95 | p999 | max |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `eth_feeHistory` | `blocks_5` | 1000 | 0.0% | 7.9 | 13.1 | 24.4 | 28.2 |
| `eth_feeHistory` | `blocks_50` | 1000 | 0.0% | 45.7 | 65.1 | 83.7 | 92.7 |
| `eth_feeHistory` | `blocks_256` | 1000 | 0.0% | 224.6 | 300.0 | 334.1 | 336.7 |
| `eth_feeHistory` | `blocks_1024` | 1000 | 0.0% | 252.7 | 327.1 | 393.4 | 403.1 |
| `eth_getBlockByHash` | `tx_hashes` | 2000 | 0.0% | 1.5 | 12.3 | 35.0 | 59.5 |
| `eth_getBlockByHash` | `full_txs` | 2000 | 0.0% | 2.6 | 23.3 | 56.9 | 77.3 |
| `eth_getBlockByNumber` | `tx_hashes` | 2000 | 0.0% | 1.3 | 7.5 | 55.1 | 92.0 |
| `eth_getBlockByNumber` | `full_txs` | 2000 | 0.0% | 2.3 | 12.0 | 48.0 | 51.3 |
| `eth_getBalance` | `sender` | 1336 | 0.0% | 1.6 | 3.4 | 5.7 | 6.0 |
| `eth_getBalance` | `alt_sender` | 1332 | 0.0% | 1.6 | 3.4 | 5.6 | 13.7 |
| `eth_getBalance` | `contract` | 1332 | 0.0% | 1.6 | 2.2 | 5.3 | 9.5 |
| `eth_getStorageAt` | `usdc_impl` | 1336 | 0.0% | 1.6 | 1.8 | 3.9 | 4.5 |
| `eth_getStorageAt` | `block_contract_slot0` | 1332 | 0.0% | 1.6 | 2.4 | 5.0 | 5.3 |
| `eth_getStorageAt` | `usdc_slot0` | 1332 | 0.0% | 1.6 | 1.8 | 4.4 | 4.8 |
| `eth_getTransactionCount` | `sender` | 1336 | 0.0% | 1.6 | 1.9 | 6.6 | 11.6 |
| `eth_getTransactionCount` | `alt_sender` | 1332 | 0.0% | 1.6 | 1.9 | 4.6 | 7.1 |
| `eth_getTransactionCount` | `contract` | 1332 | 0.0% | 1.6 | 1.9 | 4.9 | 9.9 |
| `eth_getCode` | `usdc_proxy` | 1336 | 0.0% | 1.6 | 1.9 | 6.7 | 9.1 |
| `eth_getCode` | `block_contract` | 1332 | 0.0% | 1.6 | 2.1 | 12.3 | 15.5 |
| `eth_getCode` | `multicall3` | 1332 | 0.0% | 1.6 | 1.9 | 12.5 | 20.7 |
| `eth_call` | `usdc_total_supply` | 668 | 0.0% | 1.9 | 4.5 | 128.9 | 244.2 |
| `eth_call` | `usdc_balance_of` | 668 | 0.0% | 2.0 | 5.2 | 250.9 | 252.8 |
| `eth_call` | `multicall3_batch_20` | 668 | 0.0% | 4.5 | 13.3 | 261.1 | 266.8 |
| `eth_call` | `uniswap_v3_quote_10eth` | 668 | 0.0% | 2.5 | 7.2 | 246.8 | 254.0 |
| `eth_call` | `uniswap_v3_quote_500eth` | 664 | 0.0% | 5.2 | 60.1 | 564.2 | 575.9 |
| `eth_call` | `state_override_quote` | 664 | 0.0% | 2.6 | 9.4 | 256.8 | 257.0 |
| `eth_simulateV1` | `single_block_1call` | 1336 | 0.0% | 2.0 | 3.3 | 6.5 | 11.8 |
| `eth_simulateV1` | `single_block_3calls` | 1332 | 0.0% | 2.1 | 3.3 | 13.0 | 22.1 |
| `eth_simulateV1` | `multi_block_3blocks` | 1332 | 0.0% | 2.4 | 5.4 | 11.5 | 16.7 |
| `eth_getTransactionByHash` | `default_tx` | 1336 | 0.0% | 1.7 | 2.7 | 7.2 | 21.7 |
| `eth_getTransactionByHash` | `high_gas_tx` | 1332 | 0.0% | 1.7 | 2.7 | 6.0 | 6.2 |
| `eth_getTransactionByHash` | `low_gas_tx` | 1332 | 0.0% | 1.7 | 2.6 | 3.9 | 3.9 |
| `eth_getTransactionByBlockHashAndIndex` | `default_tx` | 1336 | 0.0% | 1.2 | 1.4 | 5.8 | 7.6 |
| `eth_getTransactionByBlockHashAndIndex` | `high_gas_tx` | 1332 | 0.0% | 1.2 | 1.5 | 10.8 | 23.3 |
| `eth_getTransactionByBlockHashAndIndex` | `low_gas_tx` | 1332 | 0.0% | 1.2 | 1.4 | 6.6 | 7.8 |
| `eth_getTransactionByBlockNumberAndIndex` | `default_tx` | 1336 | 0.0% | 1.2 | 1.5 | 9.4 | 13.8 |
| `eth_getTransactionByBlockNumberAndIndex` | `high_gas_tx` | 1332 | 0.0% | 1.2 | 1.5 | 9.2 | 10.4 |
| `eth_getTransactionByBlockNumberAndIndex` | `low_gas_tx` | 1332 | 0.0% | 1.2 | 1.5 | 4.8 | 6.4 |
| `eth_getTransactionReceipt` | `default_tx` | 1336 | 0.0% | 1.7 | 2.5 | 9.8 | 10.6 |
| `eth_getTransactionReceipt` | `high_gas_tx` | 1332 | 0.0% | 2.1 | 3.4 | 13.0 | 18.6 |
| `eth_getTransactionReceipt` | `low_gas_tx` | 1332 | 0.0% | 1.7 | 2.6 | 12.8 | 26.9 |
| `eth_getLogs` | `range_1_addr` | 668 | 0.0% | 41.0 | 130.2 | 224.8 | 238.3 |
| `eth_getLogs` | `range_10_addr` | 668 | 0.0% | 68.8 | 205.8 | 441.3 | 443.5 |
| `eth_getLogs` | `range_25_addr_topic` | 668 | 0.0% | 76.6 | 284.3 | 626.2 | 629.7 |
| `eth_getLogs` | `range_20_usdc_transfer` | 668 | 0.0% | 173.9 | 336.4 | 528.8 | 540.0 |
| `eth_getLogs` | `range_200_usdc_approval` | 664 | 0.0% | 285.9 | 468.8 | 862.1 | 887.5 |
| `eth_getLogs` | `range_5_unfiltered` | 664 | 0.0% | 382.0 | 579.8 | 927.7 | 952.0 |
| `eth_getFilterLogs` | `range_1_addr` | 668 | 0.0% | 21.7 | 122.4 | 255.1 | 255.5 |
| `eth_getFilterLogs` | `range_10_addr` | 668 | 0.0% | 43.1 | 156.9 | 339.5 | 360.9 |
| `eth_getFilterLogs` | `range_25_addr_topic` | 668 | 0.0% | 51.5 | 196.5 | 447.7 | 478.0 |
| `eth_getFilterLogs` | `range_20_usdc_transfer` | 668 | 0.0% | 108.0 | 231.0 | 338.6 | 365.1 |
| `eth_getFilterLogs` | `range_200_usdc_approval` | 664 | 0.0% | 208.2 | 348.7 | 558.5 | 587.2 |
| `eth_getFilterLogs` | `range_5_unfiltered` | 664 | 0.0% | 196.7 | 318.6 | 553.4 | 605.6 |
| `debug_traceTransaction` | `callTracer_low_gas` | 1000 | 0.0% | 47.5 | 491.2 | 2206.8 | 2483.1 |
| `debug_traceTransaction` | `callTracer_high_gas` | 1000 | 0.0% | 384.1 | 1226.9 | 3154.9 | 3208.5 |
| `debug_traceTransaction` | `callTracer_top_only` | 1000 | 0.0% | 381.9 | 1321.3 | 4733.8 | 5973.8 |
| `debug_traceTransaction` | `prestateTracer` | 1000 | 0.0% | 8.7 | 26.7 | 161.2 | 194.6 |
| `debug_traceBlockByNumber` | `callTracer` | 1336 | 0.0% | 757.4 | 1493.1 | 2977.3 | 3093.0 |
| `debug_traceBlockByNumber` | `callTracer_top_only` | 1332 | 0.0% | 620.5 | 1131.1 | 2075.4 | 2251.6 |
| `debug_traceBlockByNumber` | `prestateTracer` | 1325 | 0.5% | 2225.4 | 5049.8 | 10641.0 | 11530.4 |

## Correctness Golden Snapshots

| Method | 30d | 90d | 180d | 400d |
| --- | --- | --- | --- | --- |
| `eth_feeHistory` | `exact_match` (None/4) | `exact_match` (None/4) | `exact_match` (None/4) | `exact_match` (None/4) |
| `eth_getBlockByHash` | `exact_match` (None/2) | `exact_match` (None/2) | `exact_match` (None/2) | `exact_match` (None/2) |
| `eth_getBlockByNumber` | `exact_match` (None/2) | `exact_match` (None/2) | `exact_match` (None/2) | `exact_match` (None/2) |
| `eth_getBlockReceipts` | `exact_match` | `exact_match` | `exact_match` | `exact_match` |
| `eth_getBlockTransactionCountByHash` | `exact_match` | `exact_match` | `exact_match` | `exact_match` |
| `eth_getBlockTransactionCountByNumber` | `exact_match` | `exact_match` | `exact_match` | `exact_match` |
| `eth_getBalance` | `exact_match` (None/3) | `exact_match` (None/3) | `exact_match` (None/3) | `exact_match` (None/3) |
| `eth_getStorageAt` | `exact_match` (None/3) | `exact_match` (None/3) | `exact_match` (None/3) | `exact_match` (None/3) |
| `eth_getTransactionCount` | `exact_match` (None/3) | `exact_match` (None/3) | `exact_match` (None/3) | `exact_match` (None/3) |
| `eth_getCode` | `exact_match` (None/3) | `exact_match` (None/3) | `exact_match` (None/3) | `exact_match` (None/3) |
| `eth_call` | `exact_match` (None/6) | `exact_match` (None/6) | `exact_match` (None/6) | `exact_match` (None/6) |
| `eth_simulateV1` | `exact_match` (None/3) | `exact_match` (None/3) | `exact_match` (None/3) | `exact_match` (None/3) |
| `eth_getTransactionByHash` | `exact_match` (None/3) | `exact_match` (None/3) | `exact_match` (None/3) | `exact_match` (None/3) |
| `eth_getTransactionByBlockHashAndIndex` | `exact_match` (None/3) | `exact_match` (None/3) | `exact_match` (None/3) | `exact_match` (None/3) |
| `eth_getTransactionByBlockNumberAndIndex` | `exact_match` (None/3) | `exact_match` (None/3) | `exact_match` (None/3) | `exact_match` (None/3) |
| `eth_getTransactionReceipt` | `exact_match` (None/3) | `exact_match` (None/3) | `exact_match` (None/3) | `exact_match` (None/3) |
| `eth_getLogs` | `exact_match` (None/6) | `exact_match` (None/6) | `exact_match` (None/6) | `exact_match` (None/6) |
| `eth_getFilterLogs` | `exact_match` (None/6) | `exact_match` (None/6) | `exact_match` (None/6) | `exact_match` (None/6) |
| `debug_traceTransaction` | `exact_match` (None/4) | `exact_match` (None/4) | `exact_match` (None/4) | `exact_match` (None/4) |
| `debug_traceBlockByNumber` | `variant_mismatch` (None/3) | `variant_mismatch` (None/3) | `variant_mismatch` (None/3) | `variant_mismatch` (None/3) |
| `trace_block` | `exact_match` | `exact_match` | `exact_match` | `exact_match` |
