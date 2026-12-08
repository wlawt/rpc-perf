# Base Read RPC Baseline Report (`reference`)

## Run Metadata

- **Captured (UTC)**: `2026-12-08T14:46:41Z`
- **Captured (EST)**: `2026-12-08T09:46:41-05:00`
- **Fixture SHA-256**: `8d600ffb9f743636`
- **Samples per (method, age) bucket**: `12`
- **Max RPS**: `5.0` (concurrency: `5`)
- **HTTP version**: `HTTP/1.1`
- **Note**: Provisional sample size (`< 1000`/bucket). Run `just reference` (1000 samples/bucket at max 5 req/s) for statistically grounded `p999`.

## Latency Summary by Method (ms)

| Method | n_ok | err% | min | p50 | p90 | p95 | p99 | p999 | max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `eth_feeHistory` | 48 | 0.0% | 92.4 | 174.4 | 254.4 | 264.2 | 287.5 | 300.3 | 301.7 |
| `eth_getBlockByHash` | 48 | 0.0% | 91.0 | 144.7 | 196.9 | 205.1 | 227.4 | 241.7 | 243.3 |
| `eth_getBlockByNumber` | 48 | 0.0% | 96.5 | 187.6 | 419.4 | 498.1 | 657.5 | 734.4 | 743.0 |
| `eth_getBlockReceipts` | 48 | 0.0% | 139.0 | 268.8 | 346.2 | 387.9 | 437.3 | 446.8 | 447.9 |
| `eth_getBlockTransactionCountByHash` | 48 | 0.0% | 130.5 | 138.1 | 148.8 | 163.9 | 330.2 | 354.1 | 356.8 |
| `eth_getBlockTransactionCountByNumber` | 48 | 0.0% | 94.0 | 137.5 | 145.8 | 150.2 | 228.4 | 272.9 | 277.9 |
| `eth_getBalance` | 48 | 0.0% | 132.0 | 139.1 | 143.3 | 144.3 | 158.8 | 166.4 | 167.2 |
| `eth_getStorageAt` | 48 | 0.0% | 131.6 | 138.7 | 142.1 | 150.9 | 159.8 | 165.0 | 165.5 |
| `eth_getTransactionCount` | 48 | 0.0% | 130.9 | 137.3 | 141.8 | 146.7 | 152.6 | 155.6 | 155.9 |
| `eth_getCode` | 48 | 0.0% | 130.6 | 138.5 | 145.8 | 159.1 | 267.6 | 309.5 | 314.2 |
| `eth_call` | 48 | 0.0% | 91.3 | 135.8 | 143.8 | 192.9 | 231.1 | 236.3 | 236.9 |
| `eth_simulateV1` | 48 | 0.0% | 131.9 | 138.7 | 143.6 | 148.5 | 153.9 | 154.7 | 154.8 |
| `eth_getTransactionByHash` | 48 | 0.0% | 131.8 | 138.2 | 141.6 | 143.4 | 147.2 | 147.9 | 148.0 |
| `eth_getTransactionByBlockHashAndIndex` | 48 | 0.0% | 132.5 | 138.8 | 152.4 | 183.2 | 295.2 | 313.5 | 315.5 |
| `eth_getTransactionByBlockNumberAndIndex` | 48 | 0.0% | 130.7 | 138.0 | 153.8 | 190.0 | 227.9 | 232.5 | 233.0 |
| `eth_getTransactionReceipt` | 48 | 0.0% | 92.7 | 138.6 | 158.0 | 166.4 | 316.9 | 321.9 | 322.4 |
| `eth_getLogs` | 48 | 0.0% | 92.4 | 280.8 | 530.9 | 593.8 | 636.0 | 642.5 | 643.3 |
| `eth_getFilterLogs` | 48 | 0.0% | 101.3 | 303.1 | 627.6 | 715.5 | 892.8 | 1029.2 | 1044.4 |
| `debug_traceTransaction` | 48 | 0.0% | 95.7 | 208.1 | 804.7 | 822.1 | 1034.2 | 1119.7 | 1129.2 |
| `debug_traceBlockByNumber` | 48 | 0.0% | 101.7 | 896.7 | 2162.1 | 3081.8 | 4524.5 | 5120.2 | 5186.4 |
| `trace_block` | 0 | 100.0% | - | - | - | - | - | - | - |

## Latency by Historical Age (p50 / p95 / p999 ms)

| Method | 30d | 90d | 180d | 400d |
| --- | --- | --- | --- | --- |
| `eth_feeHistory` | 181.6 / 246.4 / 265.8 | 160.8 / 279.1 / 301.2 | 164.5 / 252.6 / 254.0 | 162.3 / 247.0 / 271.1 |
| `eth_getBlockByHash` | 138.2 / 144.7 / 145.0 | 166.4 / 223.4 / 242.9 | 172.0 / 200.9 / 201.5 | 173.3 / 201.7 / 209.4 |
| `eth_getBlockByNumber` | 138.8 / 156.7 / 159.7 | 187.4 / 259.9 / 277.7 | 230.4 / 612.9 / 740.4 | 308.5 / 517.9 / 560.3 |
| `eth_getBlockReceipts` | 176.0 / 220.0 / 223.3 | 320.9 / 435.5 / 447.6 | 291.4 / 342.7 / 353.4 | 266.2 / 323.0 / 331.8 |
| `eth_getBlockTransactionCountByHash` | 137.7 / 161.4 / 168.1 | 135.3 / 140.4 / 141.7 | 137.0 / 325.6 / 356.2 | 139.9 / 148.2 / 149.4 |
| `eth_getBlockTransactionCountByNumber` | 137.0 / 206.7 / 276.4 | 138.2 / 147.3 / 150.5 | 137.4 / 156.5 / 172.3 | 137.1 / 144.8 / 149.3 |
| `eth_getBalance` | 137.7 / 157.4 / 167.0 | 139.6 / 142.9 / 143.1 | 139.6 / 141.7 / 142.7 | 139.7 / 144.2 / 144.5 |
| `eth_getStorageAt` | 136.7 / 140.0 / 140.7 | 137.0 / 152.6 / 165.3 | 139.7 / 146.7 / 152.4 | 139.9 / 150.4 / 153.4 |
| `eth_getTransactionCount` | 139.2 / 143.1 / 144.3 | 137.3 / 140.2 / 141.7 | 137.2 / 148.3 / 148.7 | 135.2 / 146.9 / 155.8 |
| `eth_getCode` | 139.5 / 146.9 / 150.5 | 139.1 / 259.7 / 313.1 | 136.8 / 150.3 / 160.0 | 137.8 / 140.8 / 142.4 |
| `eth_call` | 137.7 / 142.9 / 148.2 | 136.3 / 230.1 / 236.8 | 135.7 / 139.3 / 139.7 | 135.1 / 176.6 / 216.2 |
| `eth_simulateV1` | 138.8 / 141.5 / 141.7 | 140.8 / 151.6 / 152.8 | 137.6 / 149.1 / 154.7 | 134.9 / 141.3 / 143.2 |
| `eth_getTransactionByHash` | 138.3 / 141.5 / 141.6 | 136.2 / 140.3 / 140.3 | 139.5 / 144.6 / 147.9 | 138.2 / 145.2 / 146.2 |
| `eth_getTransactionByBlockHashAndIndex` | 137.5 / 291.7 / 315.1 | 139.2 / 148.0 / 151.0 | 138.7 / 148.3 / 155.3 | 140.2 / 142.6 / 142.9 |
| `eth_getTransactionByBlockNumberAndIndex` | 135.6 / 145.8 / 147.6 | 137.2 / 149.2 / 153.7 | 146.7 / 217.7 / 232.7 | 139.0 / 184.6 / 221.5 |
| `eth_getTransactionReceipt` | 137.5 / 157.1 / 163.6 | 141.1 / 316.0 / 322.3 | 140.0 / 159.1 / 166.7 | 138.5 / 155.3 / 165.3 |
| `eth_getLogs` | 145.7 / 162.6 / 167.3 | 402.6 / 634.7 / 643.1 | 299.0 / 491.0 / 549.2 | 320.7 / 593.6 / 594.2 |
| `eth_getFilterLogs` | 142.6 / 159.1 / 159.5 | 357.3 / 605.1 / 625.9 | 355.5 / 864.1 / 1040.8 | 430.8 / 717.4 / 721.8 |
| `debug_traceTransaction` | 149.4 / 237.7 / 248.2 | 477.2 / 820.8 / 824.5 | 205.7 / 805.0 / 805.8 | 356.2 / 1018.0 / 1127.0 |
| `debug_traceBlockByNumber` | 189.6 / 295.1 / 299.4 | 1305.1 / 2914.3 / 3760.8 | 1196.5 / 1998.0 / 2048.4 | 1353.6 / 4236.2 / 5167.4 |
| `trace_block` | err (`rpc:-32601`) | err (`rpc:-32601`) | err (`rpc:-32601`) | err (`rpc:-32601`) |

## Latency by Method & Query Variant (ms)

| Method | Variant | n_ok | err% | p50 | p95 | p999 | max |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `eth_feeHistory` | `blocks_5` | 12 | 0.0% | 117.3 | 201.3 | 264.8 | 266.1 |
| `eth_feeHistory` | `blocks_50` | 12 | 0.0% | 125.3 | 152.2 | 154.8 | 154.8 |
| `eth_feeHistory` | `blocks_256` | 12 | 0.0% | 187.4 | 206.6 | 209.5 | 209.6 |
| `eth_feeHistory` | `blocks_1024` | 12 | 0.0% | 247.3 | 285.1 | 301.4 | 301.7 |
| `eth_getBlockByHash` | `tx_hashes` | 24 | 0.0% | 138.1 | 165.2 | 169.7 | 169.8 |
| `eth_getBlockByHash` | `full_txs` | 24 | 0.0% | 182.7 | 209.2 | 242.5 | 243.3 |
| `eth_getBlockByNumber` | `tx_hashes` | 24 | 0.0% | 156.8 | 403.6 | 735.4 | 743.0 |
| `eth_getBlockByNumber` | `full_txs` | 24 | 0.0% | 207.2 | 502.9 | 559.9 | 561.2 |
| `eth_getBalance` | `sender` | 16 | 0.0% | 139.0 | 143.3 | 144.5 | 144.5 |
| `eth_getBalance` | `alt_sender` | 16 | 0.0% | 139.3 | 145.3 | 149.3 | 149.4 |
| `eth_getBalance` | `contract` | 16 | 0.0% | 139.1 | 149.8 | 166.9 | 167.2 |
| `eth_getStorageAt` | `usdc_impl` | 16 | 0.0% | 137.8 | 144.8 | 152.3 | 152.5 |
| `eth_getStorageAt` | `block_contract_slot0` | 16 | 0.0% | 139.0 | 149.4 | 153.3 | 153.4 |
| `eth_getStorageAt` | `usdc_slot0` | 16 | 0.0% | 138.1 | 147.9 | 165.2 | 165.5 |
| `eth_getTransactionCount` | `sender` | 16 | 0.0% | 136.1 | 147.2 | 155.8 | 155.9 |
| `eth_getTransactionCount` | `alt_sender` | 16 | 0.0% | 138.2 | 142.5 | 147.9 | 148.0 |
| `eth_getTransactionCount` | `contract` | 16 | 0.0% | 137.9 | 143.8 | 148.7 | 148.8 |
| `eth_getCode` | `usdc_proxy` | 16 | 0.0% | 138.9 | 198.7 | 311.9 | 314.2 |
| `eth_getCode` | `block_contract` | 16 | 0.0% | 138.5 | 145.5 | 150.5 | 150.6 |
| `eth_getCode` | `multicall3` | 16 | 0.0% | 137.5 | 160.6 | 214.0 | 215.1 |
| `eth_call` | `usdc_total_supply` | 12 | 0.0% | 137.0 | 180.0 | 223.6 | 224.5 |
| `eth_call` | `usdc_balance_of` | 12 | 0.0% | 136.8 | 142.2 | 142.3 | 142.3 |
| `eth_call` | `usdc_symbol` | 12 | 0.0% | 138.7 | 179.2 | 216.2 | 217.0 |
| `eth_call` | `multicall3_batch` | 12 | 0.0% | 96.2 | 173.8 | 235.6 | 236.9 |
| `eth_simulateV1` | `single_block_1call` | 16 | 0.0% | 139.4 | 151.2 | 152.8 | 152.9 |
| `eth_simulateV1` | `single_block_3calls` | 16 | 0.0% | 137.5 | 147.1 | 154.6 | 154.8 |
| `eth_simulateV1` | `multi_block_3blocks` | 16 | 0.0% | 138.3 | 141.9 | 142.1 | 142.1 |
| `eth_getTransactionByHash` | `default_tx` | 16 | 0.0% | 136.5 | 141.1 | 141.5 | 141.5 |
| `eth_getTransactionByHash` | `high_gas_tx` | 16 | 0.0% | 138.1 | 146.6 | 148.0 | 148.0 |
| `eth_getTransactionByHash` | `low_gas_tx` | 16 | 0.0% | 140.1 | 142.4 | 144.3 | 144.3 |
| `eth_getTransactionByBlockHashAndIndex` | `default_tx` | 16 | 0.0% | 138.0 | 195.5 | 313.1 | 315.5 |
| `eth_getTransactionByBlockHashAndIndex` | `high_gas_tx` | 16 | 0.0% | 139.4 | 150.4 | 174.1 | 174.6 |
| `eth_getTransactionByBlockHashAndIndex` | `low_gas_tx` | 16 | 0.0% | 138.7 | 208.9 | 270.9 | 272.2 |
| `eth_getTransactionByBlockNumberAndIndex` | `default_tx` | 16 | 0.0% | 143.0 | 209.5 | 222.0 | 222.2 |
| `eth_getTransactionByBlockNumberAndIndex` | `high_gas_tx` | 16 | 0.0% | 136.7 | 173.7 | 231.8 | 233.0 |
| `eth_getTransactionByBlockNumberAndIndex` | `low_gas_tx` | 16 | 0.0% | 138.0 | 149.3 | 150.3 | 150.3 |
| `eth_getTransactionReceipt` | `default_tx` | 16 | 0.0% | 137.1 | 190.4 | 319.8 | 322.4 |
| `eth_getTransactionReceipt` | `high_gas_tx` | 16 | 0.0% | 144.1 | 165.9 | 166.9 | 166.9 |
| `eth_getTransactionReceipt` | `low_gas_tx` | 16 | 0.0% | 138.9 | 191.4 | 308.3 | 310.7 |
| `eth_getLogs` | `range_1_addr` | 8 | 0.0% | 139.9 | 351.5 | 367.2 | 367.5 |
| `eth_getLogs` | `range_10_addr` | 8 | 0.0% | 240.4 | 405.9 | 410.3 | 410.4 |
| `eth_getLogs` | `range_25_addr_topic` | 8 | 0.0% | 267.4 | 541.3 | 593.1 | 594.2 |
| `eth_getLogs` | `range_20_usdc_transfer` | 8 | 0.0% | 285.8 | 451.8 | 466.7 | 467.0 |
| `eth_getLogs` | `range_200_usdc_approval` | 8 | 0.0% | 320.7 | 560.8 | 641.6 | 643.3 |
| `eth_getLogs` | `range_5_unfiltered` | 8 | 0.0% | 513.6 | 615.6 | 627.5 | 627.7 |
| `eth_getFilterLogs` | `range_1_addr` | 8 | 0.0% | 143.3 | 215.4 | 229.3 | 229.6 |
| `eth_getFilterLogs` | `range_10_addr` | 8 | 0.0% | 241.5 | 612.9 | 719.7 | 721.9 |
| `eth_getFilterLogs` | `range_25_addr_topic` | 8 | 0.0% | 394.8 | 600.0 | 621.2 | 621.6 |
| `eth_getFilterLogs` | `range_20_usdc_transfer` | 8 | 0.0% | 336.3 | 512.4 | 581.0 | 582.4 |
| `eth_getFilterLogs` | `range_200_usdc_approval` | 8 | 0.0% | 336.0 | 671.5 | 715.7 | 716.6 |
| `eth_getFilterLogs` | `range_5_unfiltered` | 8 | 0.0% | 569.9 | 928.6 | 1042.0 | 1044.4 |
| `debug_traceTransaction` | `callTracer_low_gas` | 12 | 0.0% | 192.4 | 357.4 | 402.1 | 403.0 |
| `debug_traceTransaction` | `callTracer_high_gas` | 12 | 0.0% | 553.2 | 961.6 | 1125.9 | 1129.2 |
| `debug_traceTransaction` | `callTracer_top_only` | 12 | 0.0% | 484.4 | 855.0 | 925.6 | 927.0 |
| `debug_traceTransaction` | `prestateTracer` | 12 | 0.0% | 133.0 | 302.5 | 367.3 | 368.6 |
| `debug_traceBlockByNumber` | `callTracer` | 16 | 0.0% | 1012.2 | 1747.7 | 2111.0 | 2118.4 |
| `debug_traceBlockByNumber` | `callTracer_top_only` | 16 | 0.0% | 634.6 | 1087.0 | 1408.9 | 1415.5 |
| `debug_traceBlockByNumber` | `prestateTracer` | 16 | 0.0% | 1877.6 | 4130.1 | 5165.3 | 5186.4 |

## Correctness Golden Snapshots

| Method | 30d | 90d | 180d | 400d |
| --- | --- | --- | --- | --- |
| `eth_feeHistory` | ok (4/4 variants) | ok (4/4 variants) | ok (4/4 variants) | ok (4/4 variants) |
| `eth_getBlockByHash` | ok (2/2 variants) | ok (2/2 variants) | ok (2/2 variants) | ok (2/2 variants) |
| `eth_getBlockByNumber` | ok (2/2 variants) | ok (2/2 variants) | ok (2/2 variants) | ok (2/2 variants) |
| `eth_getBlockReceipts` | ok (`44810205`, 20448B) | ok (`4a28455e`, 1184403B) | ok (`7330db42`, 1860925B) | ok (`65c61c4a`, 1550581B) |
| `eth_getBlockTransactionCountByHash` | ok (`c3db94ac`, 5B) | ok (`f8a60f5f`, 6B) | ok (`876fa579`, 6B) | ok (`c01bfaa3`, 7B) |
| `eth_getBlockTransactionCountByNumber` | ok (`c3db94ac`, 5B) | ok (`f8a60f5f`, 6B) | ok (`876fa579`, 6B) | ok (`c01bfaa3`, 7B) |
| `eth_getBalance` | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) |
| `eth_getStorageAt` | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) |
| `eth_getTransactionCount` | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) |
| `eth_getCode` | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) |
| `eth_call` | ok (4/4 variants) | ok (4/4 variants) | ok (4/4 variants) | ok (4/4 variants) |
| `eth_simulateV1` | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) |
| `eth_getTransactionByHash` | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) |
| `eth_getTransactionByBlockHashAndIndex` | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) |
| `eth_getTransactionByBlockNumberAndIndex` | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) |
| `eth_getTransactionReceipt` | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) |
| `eth_getLogs` | ok (6/6 variants) | ok (6/6 variants) | ok (6/6 variants) | ok (6/6 variants) |
| `eth_getFilterLogs` | ok (6/6 variants) | ok (6/6 variants) | ok (6/6 variants) | ok (6/6 variants) |
| `debug_traceTransaction` | ok (4/4 variants) | ok (4/4 variants) | ok (4/4 variants) | ok (4/4 variants) |
| `debug_traceBlockByNumber` | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) |
| `trace_block` | `reference_unsupported` | `reference_unsupported` | `reference_unsupported` | `reference_unsupported` |
