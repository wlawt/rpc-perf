# Base Read RPC Baseline Report (`localhost`)

## Run Metadata

- **Captured (UTC)**: `2026-12-08T10:24:06Z`
- **Captured (EST)**: `2026-12-08T05:24:06-05:00`
- **Fixture SHA-256**: `707cc8626e603860`
- **Samples per (method, age) bucket**: `1000`
- **Max RPS**: `5.0` (concurrency: `5`)
- **HTTP version**: `HTTP/1.1`

## Latency Summary by Method (ms)

| Method | n_ok | err% | min | p50 | p90 | p95 | p99 | p999 | max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `eth_feeHistory` | 4000 | 0.0% | 2.2 | 2.6 | 3.0 | 3.2 | 4.0 | 8.7 | 14.7 |
| `eth_getBlockByHash` | 4000 | 0.0% | 0.9 | 1.3 | 1.4 | 1.4 | 2.1 | 3.2 | 8.6 |
| `eth_getBlockByNumber` | 4000 | 0.0% | 0.9 | 1.3 | 1.4 | 1.4 | 2.1 | 2.8 | 14.2 |
| `eth_getBlockReceipts` | 4000 | 0.0% | 3.0 | 5.1 | 7.1 | 7.6 | 8.6 | 11.2 | 19.4 |
| `eth_getBlockTransactionCountByHash` | 4000 | 0.0% | 0.8 | 1.2 | 1.3 | 1.3 | 1.9 | 2.6 | 5.9 |
| `eth_getBlockTransactionCountByNumber` | 4000 | 0.0% | 0.8 | 1.2 | 1.3 | 1.4 | 1.9 | 3.8 | 13.8 |
| `eth_getBalance` | 4000 | 0.0% | 1.0 | 1.6 | 1.8 | 1.9 | 2.3 | 5.1 | 10.9 |
| `eth_getStorageAt` | 4000 | 0.0% | 1.0 | 1.6 | 1.7 | 1.8 | 2.3 | 6.3 | 14.1 |
| `eth_getTransactionCount` | 4000 | 0.0% | 1.0 | 1.6 | 1.8 | 1.9 | 2.3 | 5.3 | 10.7 |
| `eth_getCode` | 4000 | 0.0% | 1.0 | 1.6 | 1.7 | 1.8 | 2.3 | 4.6 | 15.0 |
| `eth_call` | 4000 | 0.0% | 1.4 | 1.9 | 2.0 | 2.1 | 5.1 | 7.7 | 13.0 |
| `eth_simulateV1` | 4000 | 0.0% | 1.4 | 2.1 | 2.3 | 2.6 | 6.8 | 10.8 | 18.4 |
| `eth_getTransactionByHash` | 4000 | 0.0% | 1.1 | 1.6 | 1.8 | 1.8 | 2.4 | 7.0 | 20.7 |
| `eth_getTransactionByBlockHashAndIndex` | 4000 | 0.0% | 0.8 | 1.2 | 1.3 | 1.3 | 2.0 | 4.3 | 10.8 |
| `eth_getTransactionByBlockNumberAndIndex` | 4000 | 0.0% | 0.8 | 1.2 | 1.3 | 1.4 | 2.0 | 3.7 | 15.3 |
| `eth_getTransactionReceipt` | 4000 | 0.0% | 1.3 | 1.9 | 2.1 | 2.2 | 2.7 | 7.2 | 17.3 |
| `eth_getLogs` | 4000 | 0.0% | 1.4 | 2.3 | 2.9 | 3.0 | 3.3 | 8.8 | 14.0 |
| `eth_getFilterLogs` | 4000 | 0.0% | 1.3 | 2.3 | 2.9 | 3.1 | 3.4 | 3.9 | 12.0 |
| `debug_traceTransaction` | 4000 | 0.0% | 1.8 | 3.2 | 6.0 | 12.2 | 16.5 | 47.8 | 69.1 |
| `debug_traceBlockByNumber` | 4000 | 0.0% | 282.9 | 514.3 | 747.3 | 837.8 | 879.0 | 966.3 | 1054.8 |
| `trace_block` | 4000 | 0.0% | 289.9 | 531.4 | 772.7 | 858.1 | 883.5 | 1013.7 | 1043.6 |

## Latency by Historical Age (p50 / p95 / p999 ms)

| Method | 30d | 90d | 180d | 400d |
| --- | --- | --- | --- | --- |
| `eth_feeHistory` | 2.6 / 3.2 / 9.6 | 2.6 / 3.3 / 11.5 | 2.6 / 3.2 / 4.9 | 2.6 / 3.3 / 7.3 |
| `eth_getBlockByHash` | 1.2 / 1.4 / 3.2 | 1.2 / 1.4 / 7.2 | 1.3 / 1.4 / 3.0 | 1.3 / 1.4 / 2.6 |
| `eth_getBlockByNumber` | 1.3 / 1.4 / 2.6 | 1.3 / 1.4 / 2.8 | 1.3 / 1.4 / 2.6 | 1.3 / 1.4 / 2.7 |
| `eth_getBlockReceipts` | 4.3 / 5.3 / 7.8 | 4.0 / 4.8 / 7.5 | 6.2 / 8.1 / 11.5 | 6.2 / 8.0 / 10.7 |
| `eth_getBlockTransactionCountByHash` | 1.2 / 1.3 / 2.3 | 1.2 / 1.3 / 2.2 | 1.2 / 1.3 / 3.2 | 1.2 / 1.3 / 2.6 |
| `eth_getBlockTransactionCountByNumber` | 1.2 / 1.4 / 2.2 | 1.2 / 1.4 / 6.0 | 1.2 / 1.4 / 2.7 | 1.2 / 1.4 / 2.2 |
| `eth_getBalance` | 1.6 / 2.0 / 6.0 | 1.6 / 1.9 / 5.4 | 1.6 / 1.9 / 2.5 | 1.6 / 1.9 / 3.4 |
| `eth_getStorageAt` | 1.6 / 1.8 / 3.1 | 1.6 / 1.8 / 3.6 | 1.6 / 1.8 / 6.4 | 1.6 / 1.8 / 3.5 |
| `eth_getTransactionCount` | 1.6 / 2.0 / 4.5 | 1.6 / 1.9 / 3.5 | 1.6 / 1.9 / 3.0 | 1.6 / 1.9 / 6.0 |
| `eth_getCode` | 1.6 / 1.8 / 4.3 | 1.6 / 1.8 / 4.6 | 1.6 / 1.8 / 3.3 | 1.6 / 1.8 / 3.0 |
| `eth_call` | 1.9 / 2.2 / 9.8 | 1.9 / 2.1 / 5.9 | 1.9 / 2.1 / 6.1 | 1.9 / 2.1 / 5.8 |
| `eth_simulateV1` | 2.1 / 2.5 / 7.9 | 2.1 / 2.6 / 7.7 | 2.1 / 2.5 / 11.2 | 2.1 / 2.6 / 9.0 |
| `eth_getTransactionByHash` | 1.6 / 1.8 / 5.8 | 1.6 / 1.9 / 6.1 | 1.6 / 1.9 / 7.0 | 1.6 / 1.9 / 5.9 |
| `eth_getTransactionByBlockHashAndIndex` | 1.2 / 1.3 / 2.7 | 1.2 / 1.3 / 2.1 | 1.2 / 1.3 / 4.2 | 1.2 / 1.3 / 5.2 |
| `eth_getTransactionByBlockNumberAndIndex` | 1.2 / 1.3 / 2.5 | 1.2 / 1.3 / 4.3 | 1.2 / 1.4 / 3.5 | 1.2 / 1.4 / 2.6 |
| `eth_getTransactionReceipt` | 1.9 / 2.2 / 7.2 | 1.9 / 2.2 / 3.3 | 2.0 / 2.3 / 12.2 | 2.0 / 2.3 / 7.1 |
| `eth_getLogs` | 2.2 / 2.8 / 7.8 | 2.1 / 2.4 / 8.9 | 2.4 / 2.9 / 4.1 | 2.7 / 3.2 / 7.1 |
| `eth_getFilterLogs` | 2.2 / 2.8 / 3.2 | 2.1 / 2.5 / 3.1 | 2.4 / 3.0 / 3.9 | 2.7 / 3.3 / 3.9 |
| `debug_traceTransaction` | 4.1 / 7.8 / 30.3 | 3.2 / 13.0 / 66.1 | 3.4 / 5.2 / 19.3 | 2.6 / 3.7 / 13.2 |
| `debug_traceBlockByNumber` | 427.9 / 525.9 / 615.0 | 334.2 / 429.7 / 512.5 | 615.9 / 872.3 / 999.0 | 628.4 / 758.2 / 837.8 |
| `trace_block` | 435.9 / 542.3 / 619.6 | 340.6 / 435.5 / 509.7 | 618.9 / 879.0 / 1039.1 | 657.3 / 768.2 / 877.8 |

## Correctness Golden Snapshots

| Method | 30d | 90d | 180d | 400d |
| --- | --- | --- | --- | --- |
| `eth_feeHistory` | `exact_match` | `exact_match` | `exact_match` | `exact_match` |
| `eth_getBlockByHash` | `exact_match` | `exact_match` | `exact_match` | `exact_match` |
| `eth_getBlockByNumber` | `exact_match` | `exact_match` | `exact_match` | `exact_match` |
| `eth_getBlockReceipts` | `exact_match` | `exact_match` | `exact_match` | `exact_match` |
| `eth_getBlockTransactionCountByHash` | `exact_match` | `exact_match` | `exact_match` | `exact_match` |
| `eth_getBlockTransactionCountByNumber` | `exact_match` | `exact_match` | `exact_match` | `exact_match` |
| `eth_getBalance` | `exact_match` | `exact_match` | `exact_match` | `exact_match` |
| `eth_getStorageAt` | `exact_match` | `exact_match` | `exact_match` | `exact_match` |
| `eth_getTransactionCount` | `exact_match` | `exact_match` | `exact_match` | `exact_match` |
| `eth_getCode` | `exact_match` | `exact_match` | `exact_match` | `exact_match` |
| `eth_call` | `exact_match` | `exact_match` | `exact_match` | `exact_match` |
| `eth_simulateV1` | `exact_match` | `exact_match` | `exact_match` | `exact_match` |
| `eth_getTransactionByHash` | `exact_match` | `exact_match` | `exact_match` | `exact_match` |
| `eth_getTransactionByBlockHashAndIndex` | `exact_match` | `exact_match` | `exact_match` | `exact_match` |
| `eth_getTransactionByBlockNumberAndIndex` | `exact_match` | `exact_match` | `exact_match` | `exact_match` |
| `eth_getTransactionReceipt` | `exact_match` | `exact_match` | `exact_match` | `exact_match` |
| `eth_getLogs` | `exact_match` | `exact_match` | `exact_match` | `exact_match` |
| `eth_getFilterLogs` | `exact_match` | `exact_match` | `exact_match` | `exact_match` |
| `debug_traceTransaction` | `exact_match` | `exact_match` | `exact_match` | `exact_match` |
| `debug_traceBlockByNumber` | `exact_match` | `exact_match` | `exact_match` | `exact_match` |
| `trace_block` | `schema_valid_reference_unsupported` | `schema_valid_reference_unsupported` | `schema_valid_reference_unsupported` | `schema_valid_reference_unsupported` |
