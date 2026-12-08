# Base Read RPC Baseline Report (`reference`)

## Run Metadata

- **Captured (UTC)**: `2026-12-08T15:15:15Z`
- **Captured (EST)**: `2026-12-08T10:15:15-05:00`
- **Fixture SHA-256**: `49a72405cdeca3a1`
- **Samples per (method, age) bucket**: `12`
- **Max RPS**: `5.0` (concurrency: `5`)
- **HTTP version**: `HTTP/1.1`
- **Note**: Provisional sample size (`< 1000`/bucket). Run `just reference` (1000 samples/bucket at max 5 req/s) for statistically grounded `p999`.

## Latency Summary by Method (ms)

| Method | n_ok | err% | min | p50 | p90 | p95 | p99 | p999 | max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `eth_feeHistory` | 48 | 0.0% | 143.9 | 352.5 | 1179.9 | 1495.3 | 1897.8 | 1934.1 | 1938.1 |
| `eth_getBlockByHash` | 48 | 0.0% | 142.6 | 311.3 | 585.2 | 765.5 | 919.1 | 925.8 | 926.6 |
| `eth_getBlockByNumber` | 48 | 0.0% | 136.7 | 209.4 | 441.1 | 625.2 | 736.0 | 756.7 | 759.0 |
| `eth_getBlockReceipts` | 48 | 0.0% | 156.7 | 331.1 | 606.0 | 736.9 | 1145.0 | 1331.7 | 1352.4 |
| `eth_getBlockTransactionCountByHash` | 48 | 0.0% | 132.0 | 157.7 | 440.9 | 538.1 | 805.5 | 1012.5 | 1035.5 |
| `eth_getBlockTransactionCountByNumber` | 48 | 0.0% | 133.5 | 275.7 | 582.1 | 690.7 | 1031.8 | 1182.5 | 1199.2 |
| `eth_getBalance` | 48 | 0.0% | 142.9 | 361.5 | 760.0 | 887.3 | 1031.6 | 1071.2 | 1075.6 |
| `eth_getStorageAt` | 48 | 0.0% | 102.4 | 149.5 | 405.9 | 607.6 | 807.3 | 876.6 | 884.3 |
| `eth_getTransactionCount` | 48 | 0.0% | 129.7 | 161.0 | 289.4 | 391.1 | 527.0 | 529.3 | 529.5 |
| `eth_getCode` | 48 | 0.0% | 142.3 | 230.9 | 459.9 | 886.8 | 1021.9 | 1065.0 | 1069.8 |
| `eth_call` | 48 | 0.0% | 101.8 | 184.0 | 413.7 | 471.6 | 591.1 | 638.6 | 643.9 |
| `eth_simulateV1` | 48 | 0.0% | 128.6 | 156.7 | 342.8 | 355.7 | 601.0 | 693.7 | 704.0 |
| `eth_getTransactionByHash` | 48 | 0.0% | 139.1 | 204.5 | 342.1 | 392.4 | 604.6 | 740.0 | 755.0 |
| `eth_getTransactionByBlockHashAndIndex` | 48 | 0.0% | 125.9 | 141.6 | 165.6 | 180.8 | 207.6 | 208.1 | 208.2 |
| `eth_getTransactionByBlockNumberAndIndex` | 48 | 0.0% | 125.8 | 136.0 | 149.1 | 157.7 | 177.9 | 192.3 | 193.9 |
| `eth_getTransactionReceipt` | 48 | 0.0% | 126.4 | 153.4 | 238.7 | 442.2 | 679.1 | 773.9 | 784.4 |
| `eth_getLogs` | 48 | 0.0% | 95.8 | 262.2 | 444.2 | 512.6 | 699.5 | 810.3 | 822.6 |
| `eth_getFilterLogs` | 48 | 0.0% | 128.8 | 255.6 | 676.5 | 755.5 | 775.7 | 782.6 | 783.4 |
| `debug_traceTransaction` | 48 | 0.0% | 92.2 | 275.3 | 752.4 | 828.4 | 1058.5 | 1071.1 | 1072.5 |
| `debug_traceBlockByNumber` | 48 | 0.0% | 135.8 | 986.1 | 2541.3 | 3799.9 | 8642.0 | 12192.2 | 12586.7 |
| `trace_block` | 0 | 100.0% | - | - | - | - | - | - | - |

## Latency by Historical Age (p50 / p95 / p999 ms)

| Method | 30d | 90d | 180d | 400d |
| --- | --- | --- | --- | --- |
| `eth_feeHistory` | 191.3 / 376.2 / 383.7 | 454.1 / 1147.5 / 1203.0 | 223.0 / 358.6 / 383.4 | 1056.9 / 1891.0 / 1937.2 |
| `eth_getBlockByHash` | 261.5 / 545.8 / 594.0 | 531.2 / 917.8 / 926.4 | 318.1 / 504.3 / 504.4 | 223.2 / 337.7 / 356.4 |
| `eth_getBlockByNumber` | 173.6 / 231.3 / 250.7 | 180.7 / 328.2 / 394.9 | 293.0 / 732.1 / 758.5 | 240.4 / 500.6 / 645.9 |
| `eth_getBlockReceipts` | 274.6 / 633.0 / 663.6 | 310.1 / 389.1 / 393.5 | 320.3 / 418.1 / 466.4 | 558.3 / 1109.7 / 1347.5 |
| `eth_getBlockTransactionCountByHash` | 141.3 / 257.5 / 334.7 | 154.4 / 233.2 / 248.3 | 140.4 / 217.2 / 264.5 | 375.7 / 766.4 / 1030.1 |
| `eth_getBlockTransactionCountByNumber` | 154.9 / 277.8 / 306.9 | 308.9 / 553.9 / 578.0 | 474.9 / 1003.3 / 1195.3 | 288.3 / 411.8 / 428.9 |
| `eth_getBalance` | 324.8 / 586.1 / 619.0 | 539.5 / 966.7 / 1073.4 | 546.8 / 932.9 / 981.1 | 162.5 / 240.8 / 242.5 |
| `eth_getStorageAt` | 140.1 / 169.2 / 169.9 | 374.2 / 794.2 / 882.5 | 138.8 / 196.6 / 233.5 | 150.6 / 272.6 / 372.7 |
| `eth_getTransactionCount` | 141.8 / 188.0 / 197.4 | 152.9 / 238.3 / 256.9 | 201.8 / 298.9 / 333.0 | 195.3 / 526.5 / 529.5 |
| `eth_getCode` | 294.6 / 469.4 / 503.2 | 228.5 / 349.9 / 390.7 | 188.2 / 247.6 / 250.4 | 261.6 / 1013.7 / 1068.7 |
| `eth_call` | 197.5 / 530.6 / 641.6 | 170.4 / 508.6 / 531.1 | 229.2 / 385.8 / 405.0 | 148.7 / 198.4 / 198.6 |
| `eth_simulateV1` | 144.9 / 164.2 / 181.4 | 143.8 / 583.5 / 701.6 | 162.1 / 347.0 / 352.7 | 179.8 / 350.0 / 357.1 |
| `eth_getTransactionByHash` | 255.7 / 579.0 / 751.5 | 195.2 / 297.9 / 330.1 | 190.4 / 240.5 / 241.4 | 245.7 / 274.6 / 275.7 |
| `eth_getTransactionByBlockHashAndIndex` | 151.7 / 192.5 / 206.6 | 145.3 / 193.2 / 207.9 | 138.5 / 155.6 / 161.6 | 135.9 / 151.8 / 163.6 |
| `eth_getTransactionByBlockNumberAndIndex` | 138.7 / 174.4 / 193.5 | 133.1 / 142.7 / 142.8 | 136.8 / 149.2 / 151.2 | 136.8 / 153.5 / 159.9 |
| `eth_getTransactionReceipt` | 138.1 / 482.3 / 778.3 | 178.3 / 538.2 / 560.0 | 145.1 / 201.6 / 206.8 | 164.9 / 233.8 / 239.6 |
| `eth_getLogs` | 201.7 / 249.2 / 250.7 | 404.8 / 666.4 / 819.5 | 341.4 / 384.3 / 400.3 | 307.1 / 476.2 / 559.0 |
| `eth_getFilterLogs` | 152.6 / 200.4 / 209.6 | 390.4 / 767.0 / 767.1 | 329.2 / 548.8 / 570.5 | 339.7 / 756.3 / 782.8 |
| `debug_traceTransaction` | 153.4 / 219.5 / 245.9 | 543.9 / 925.4 / 1069.6 | 413.3 / 681.2 / 716.9 | 421.1 / 931.8 / 1040.6 |
| `debug_traceBlockByNumber` | 189.1 / 452.8 / 591.5 | 1148.7 / 7970.6 / 12494.4 | 1071.9 / 2042.4 / 2564.9 | 1242.0 / 3608.3 / 4124.7 |
| `trace_block` | err (`rpc:-32601`) | err (`rpc:-32601`) | err (`rpc:-32601`) | err (`rpc:-32601`) |

## Latency by Method & Query Variant (ms)

| Method | Variant | n_ok | err% | p50 | p95 | p999 | max |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `eth_feeHistory` | `blocks_5` | 16 | 0.0% | 305.3 | 1873.9 | 1936.8 | 1938.1 |
| `eth_feeHistory` | `blocks_50` | 20 | 0.0% | 251.4 | 1183.6 | 1203.7 | 1204.2 |
| `eth_feeHistory` | `blocks_256` | 0 | 0.0% | - | - | - | - |
| `eth_feeHistory` | `blocks_1024` | 12 | 0.0% | 377.0 | 682.0 | 748.3 | 749.6 |
| `eth_getBlockByHash` | `tx_hashes` | 16 | 0.0% | 211.5 | 409.7 | 591.3 | 595.0 |
| `eth_getBlockByHash` | `full_txs` | 32 | 0.0% | 340.8 | 845.1 | 926.1 | 926.6 |
| `eth_getBlockByNumber` | `tx_hashes` | 32 | 0.0% | 187.8 | 561.5 | 706.1 | 710.1 |
| `eth_getBlockByNumber` | `full_txs` | 16 | 0.0% | 273.8 | 676.4 | 757.4 | 759.0 |
| `eth_getBalance` | `sender` | 8 | 0.0% | 292.8 | 950.8 | 981.5 | 982.1 |
| `eth_getBalance` | `alt_sender` | 12 | 0.0% | 395.0 | 617.9 | 619.6 | 619.7 |
| `eth_getBalance` | `contract` | 28 | 0.0% | 361.5 | 857.4 | 1070.2 | 1075.6 |
| `eth_getStorageAt` | `usdc_impl` | 20 | 0.0% | 145.7 | 391.8 | 714.0 | 720.5 |
| `eth_getStorageAt` | `block_contract_slot0` | 16 | 0.0% | 147.8 | 515.9 | 626.0 | 628.2 |
| `eth_getStorageAt` | `usdc_slot0` | 12 | 0.0% | 160.3 | 711.0 | 880.8 | 884.3 |
| `eth_getTransactionCount` | `sender` | 4 | 0.0% | 160.7 | 257.1 | 270.2 | 270.4 |
| `eth_getTransactionCount` | `alt_sender` | 28 | 0.0% | 151.7 | 427.4 | 529.4 | 529.5 |
| `eth_getTransactionCount` | `contract` | 16 | 0.0% | 184.8 | 362.4 | 415.2 | 416.3 |
| `eth_getCode` | `usdc_proxy` | 8 | 0.0% | 202.8 | 325.3 | 336.5 | 336.7 |
| `eth_getCode` | `block_contract` | 12 | 0.0% | 261.5 | 712.7 | 962.7 | 967.8 |
| `eth_getCode` | `multicall3` | 28 | 0.0% | 236.1 | 886.8 | 1065.2 | 1069.8 |
| `eth_call` | `usdc_total_supply` | 8 | 0.0% | 171.8 | 445.0 | 529.8 | 531.5 |
| `eth_call` | `usdc_balance_of` | 8 | 0.0% | 150.0 | 276.8 | 305.0 | 305.5 |
| `eth_call` | `multicall3_batch_20` | 8 | 0.0% | 184.0 | 385.2 | 487.8 | 489.8 |
| `eth_call` | `uniswap_v3_quote_10eth` | 8 | 0.0% | 156.6 | 372.3 | 404.1 | 404.8 |
| `eth_call` | `uniswap_v3_quote_500eth` | 4 | 0.0% | 217.5 | 403.2 | 432.4 | 432.9 |
| `eth_call` | `state_override_quote` | 12 | 0.0% | 201.3 | 530.6 | 641.6 | 643.9 |
| `eth_simulateV1` | `single_block_1call` | 12 | 0.0% | 154.7 | 298.1 | 341.4 | 342.2 |
| `eth_simulateV1` | `single_block_3calls` | 16 | 0.0% | 149.4 | 434.1 | 698.6 | 704.0 |
| `eth_simulateV1` | `multi_block_3blocks` | 20 | 0.0% | 165.7 | 363.6 | 482.4 | 484.8 |
| `eth_getTransactionByHash` | `default_tx` | 24 | 0.0% | 202.1 | 397.7 | 434.2 | 435.0 |
| `eth_getTransactionByHash` | `high_gas_tx` | 8 | 0.0% | 179.7 | 269.9 | 271.1 | 271.1 |
| `eth_getTransactionByHash` | `low_gas_tx` | 16 | 0.0% | 235.4 | 465.2 | 749.2 | 755.0 |
| `eth_getTransactionByBlockHashAndIndex` | `default_tx` | 20 | 0.0% | 141.7 | 161.2 | 206.0 | 206.9 |
| `eth_getTransactionByBlockHashAndIndex` | `high_gas_tx` | 12 | 0.0% | 143.2 | 193.0 | 207.9 | 208.2 |
| `eth_getTransactionByBlockHashAndIndex` | `low_gas_tx` | 16 | 0.0% | 139.2 | 168.1 | 180.7 | 180.9 |
| `eth_getTransactionByBlockNumberAndIndex` | `default_tx` | 16 | 0.0% | 137.5 | 168.5 | 193.4 | 193.9 |
| `eth_getTransactionByBlockNumberAndIndex` | `high_gas_tx` | 16 | 0.0% | 135.4 | 147.6 | 148.2 | 148.2 |
| `eth_getTransactionByBlockNumberAndIndex` | `low_gas_tx` | 16 | 0.0% | 137.5 | 152.5 | 156.0 | 156.0 |
| `eth_getTransactionReceipt` | `default_tx` | 20 | 0.0% | 146.6 | 241.2 | 296.6 | 297.7 |
| `eth_getTransactionReceipt` | `high_gas_tx` | 16 | 0.0% | 196.8 | 616.4 | 781.0 | 784.4 |
| `eth_getTransactionReceipt` | `low_gas_tx` | 12 | 0.0% | 143.1 | 363.3 | 516.8 | 520.0 |
| `eth_getLogs` | `range_1_addr` | 12 | 0.0% | 112.7 | 312.8 | 387.1 | 388.6 |
| `eth_getLogs` | `range_10_addr` | 0 | 0.0% | - | - | - | - |
| `eth_getLogs` | `range_25_addr_topic` | 4 | 0.0% | 122.0 | 160.1 | 164.4 | 164.5 |
| `eth_getLogs` | `range_20_usdc_transfer` | 8 | 0.0% | 322.8 | 731.0 | 820.8 | 822.6 |
| `eth_getLogs` | `range_200_usdc_approval` | 24 | 0.0% | 345.9 | 461.5 | 536.9 | 538.6 |
| `eth_getLogs` | `range_5_unfiltered` | 0 | 0.0% | - | - | - | - |
| `eth_getFilterLogs` | `range_1_addr` | 0 | 0.0% | - | - | - | - |
| `eth_getFilterLogs` | `range_10_addr` | 16 | 0.0% | 184.4 | 312.9 | 337.2 | 337.7 |
| `eth_getFilterLogs` | `range_25_addr_topic` | 4 | 0.0% | 155.5 | 238.8 | 252.7 | 253.0 |
| `eth_getFilterLogs` | `range_20_usdc_transfer` | 8 | 0.0% | 343.9 | 645.5 | 706.2 | 707.4 |
| `eth_getFilterLogs` | `range_200_usdc_approval` | 8 | 0.0% | 358.5 | 698.4 | 765.6 | 766.9 |
| `eth_getFilterLogs` | `range_5_unfiltered` | 12 | 0.0% | 457.6 | 774.4 | 783.2 | 783.4 |
| `debug_traceTransaction` | `callTracer_low_gas` | 12 | 0.0% | 179.2 | 674.3 | 1064.6 | 1072.5 |
| `debug_traceTransaction` | `callTracer_high_gas` | 20 | 0.0% | 514.0 | 807.1 | 1038.1 | 1042.8 |
| `debug_traceTransaction` | `callTracer_top_only` | 8 | 0.0% | 519.7 | 828.4 | 840.8 | 841.0 |
| `debug_traceTransaction` | `prestateTracer` | 8 | 0.0% | 174.3 | 315.4 | 364.1 | 365.1 |
| `debug_traceBlockByNumber` | `callTracer` | 20 | 0.0% | 996.9 | 1779.4 | 1942.9 | 1946.2 |
| `debug_traceBlockByNumber` | `callTracer_top_only` | 16 | 0.0% | 878.6 | 1076.0 | 1080.7 | 1080.8 |
| `debug_traceBlockByNumber` | `prestateTracer` | 12 | 0.0% | 2295.3 | 7970.6 | 12494.4 | 12586.7 |

## Correctness Golden Snapshots

| Method | 30d | 90d | 180d | 400d |
| --- | --- | --- | --- | --- |
| `eth_feeHistory` | ok (4/4 variants) | ok (4/4 variants) | ok (4/4 variants) | ok (4/4 variants) |
| `eth_getBlockByHash` | ok (2/2 variants) | ok (2/2 variants) | ok (2/2 variants) | ok (2/2 variants) |
| `eth_getBlockByNumber` | ok (2/2 variants) | ok (2/2 variants) | ok (2/2 variants) | ok (2/2 variants) |
| `eth_getBlockReceipts` | ok (`89ec3a1d`, 34007B) | ok (`df882d5f`, 1111839B) | ok (`7330db42`, 1860925B) | ok (`33a2c7f0`, 2780309B) |
| `eth_getBlockTransactionCountByHash` | ok (`a0f75548`, 5B) | ok (`f99a702b`, 6B) | ok (`876fa579`, 6B) | ok (`1f0f4a0d`, 7B) |
| `eth_getBlockTransactionCountByNumber` | ok (`a0f75548`, 5B) | ok (`f99a702b`, 6B) | ok (`876fa579`, 6B) | ok (`1f0f4a0d`, 7B) |
| `eth_getBalance` | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) |
| `eth_getStorageAt` | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) |
| `eth_getTransactionCount` | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) |
| `eth_getCode` | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) | ok (3/3 variants) |
| `eth_call` | ok (6/6 variants) | ok (6/6 variants) | ok (6/6 variants) | ok (6/6 variants) |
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
