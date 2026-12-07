# Base Read RPC Baseline Report (`reference`)

## Run Metadata

- **Captured (UTC)**: `2026-12-07T16:10:09Z`
- **Captured (EST)**: `2026-12-07T11:10:09-05:00`
- **Fixture SHA-256**: `707cc8626e603860`
- **Samples per (method, age) bucket**: `5`
- **Max RPS**: `5.0` (concurrency: `5`)
- **HTTP version**: `HTTP/1.1`
- **Note**: Provisional sample size (`< 1000`/bucket). Run `just reference` (1000 samples/bucket at max 5 req/s) for statistically grounded `p999`.

## Latency Summary by Method (ms)

| Method | n_ok | err% | min | p50 | p90 | p95 | p99 | p999 | max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `eth_feeHistory` | 20 | 0.0% | 130.3 | 144.9 | 337.3 | 608.7 | 714.7 | 738.5 | 741.2 |
| `eth_getBlockByHash` | 20 | 0.0% | 127.5 | 146.6 | 234.1 | 283.4 | 378.5 | 399.9 | 402.3 |
| `eth_getBlockByNumber` | 20 | 0.0% | 136.1 | 145.8 | 155.7 | 159.8 | 165.4 | 166.6 | 166.8 |
| `eth_getBlockReceipts` | 20 | 0.0% | 210.2 | 287.7 | 359.6 | 369.7 | 482.0 | 507.3 | 510.1 |
| `eth_getBlockTransactionCountByHash` | 20 | 0.0% | 125.4 | 135.5 | 165.2 | 170.4 | 176.6 | 178.0 | 178.1 |
| `eth_getBlockTransactionCountByNumber` | 20 | 0.0% | 113.4 | 136.8 | 804.1 | 992.7 | 1137.9 | 1170.5 | 1174.2 |
| `eth_getBalance` | 20 | 0.0% | 128.9 | 138.0 | 159.1 | 163.5 | 180.5 | 184.3 | 184.8 |
| `eth_getStorageAt` | 20 | 0.0% | 90.4 | 138.5 | 148.1 | 159.9 | 195.5 | 203.5 | 204.4 |
| `eth_getTransactionCount` | 20 | 0.0% | 125.2 | 148.4 | 301.3 | 360.7 | 375.2 | 378.5 | 378.9 |
| `eth_getCode` | 20 | 0.0% | 110.0 | 140.5 | 173.9 | 176.2 | 183.3 | 184.8 | 185.0 |
| `eth_call` | 20 | 0.0% | 127.0 | 134.6 | 158.6 | 160.4 | 171.6 | 174.1 | 174.3 |
| `eth_simulateV1` | 20 | 0.0% | 100.8 | 139.8 | 173.5 | 228.3 | 326.4 | 348.4 | 350.9 |
| `eth_getTransactionByHash` | 20 | 0.0% | 97.7 | 138.4 | 171.1 | 225.8 | 236.8 | 239.3 | 239.6 |
| `eth_getTransactionByBlockHashAndIndex` | 20 | 0.0% | 131.2 | 142.3 | 208.2 | 252.9 | 317.2 | 331.7 | 333.3 |
| `eth_getTransactionByBlockNumberAndIndex` | 20 | 0.0% | 123.9 | 132.3 | 140.5 | 140.6 | 140.7 | 140.7 | 140.7 |
| `eth_getTransactionReceipt` | 20 | 0.0% | 125.8 | 132.1 | 141.5 | 152.1 | 155.6 | 156.4 | 156.5 |
| `eth_getLogs` | 20 | 0.0% | 126.3 | 137.8 | 148.4 | 153.8 | 156.1 | 156.6 | 156.7 |
| `eth_getFilterLogs` | 20 | 0.0% | 125.7 | 143.6 | 185.0 | 194.7 | 199.8 | 200.9 | 201.0 |
| `debug_traceTransaction` | 20 | 0.0% | 98.7 | 141.1 | 163.4 | 183.8 | 204.2 | 208.7 | 209.2 |
| `debug_traceBlockByNumber` | 20 | 0.0% | 509.1 | 997.2 | 1162.9 | 1219.0 | 1234.5 | 1237.9 | 1238.3 |
| `trace_block` | 0 | 100.0% | - | - | - | - | - | - | - |

## Latency by Historical Age (p50 / p95 / p999 ms)

| Method | 30d | 90d | 180d | 400d |
| --- | --- | --- | --- | --- |
| `eth_feeHistory` | 139.2 / 152.8 / 155.8 | 138.4 / 145.6 / 147.4 | 288.8 / 713.3 / 740.6 | 154.1 / 295.2 / 307.7 |
| `eth_getBlockByHash` | 229.3 / 377.3 / 401.8 | 144.6 / 162.2 / 164.4 | 138.0 / 183.8 / 194.4 | 148.5 / 165.1 / 167.3 |
| `eth_getBlockByNumber` | 145.3 / 152.3 / 153.3 | 142.6 / 162.0 / 166.7 | 150.8 / 158.6 / 159.4 | 146.2 / 146.5 / 146.5 |
| `eth_getBlockReceipts` | 277.0 / 340.9 / 351.8 | 235.5 / 253.4 / 255.2 | 301.2 / 480.6 / 509.5 | 331.3 / 358.2 / 359.2 |
| `eth_getBlockTransactionCountByHash` | 130.1 / 142.5 / 144.1 | 135.0 / 146.1 / 148.8 | 134.0 / 149.6 / 150.1 | 164.7 / 176.5 / 178.1 |
| `eth_getBlockTransactionCountByNumber` | 136.6 / 146.2 / 147.4 | 146.0 / 169.2 / 172.5 | 784.2 / 1136.0 / 1173.4 | 130.6 / 139.9 / 141.2 |
| `eth_getBalance` | 155.7 / 180.3 / 184.7 | 136.1 / 145.0 / 147.0 | 136.5 / 141.1 / 141.6 | 135.5 / 154.8 / 158.6 |
| `eth_getStorageAt` | 140.3 / 191.7 / 204.2 | 131.5 / 153.6 / 157.5 | 138.6 / 145.8 / 146.4 | 138.7 / 146.5 / 147.1 |
| `eth_getTransactionCount` | 150.2 / 320.3 / 358.9 | 146.6 / 213.0 / 218.1 | 145.9 / 163.6 / 164.6 | 236.1 / 362.1 / 378.5 |
| `eth_getCode` | 140.6 / 178.9 / 184.9 | 155.3 / 170.6 / 173.6 | 137.9 / 169.0 / 175.6 | 140.3 / 151.7 / 153.6 |
| `eth_call` | 135.3 / 148.3 / 150.5 | 135.3 / 155.5 / 159.6 | 134.0 / 143.0 / 143.7 | 133.1 / 171.2 / 174.3 |
| `eth_simulateV1` | 144.5 / 325.1 / 350.3 | 140.7 / 151.1 / 153.3 | 139.9 / 164.6 / 168.1 | 137.9 / 147.6 / 149.6 |
| `eth_getTransactionByHash` | 131.8 / 148.0 / 151.8 | 136.9 / 141.8 / 142.2 | 141.1 / 150.4 / 152.3 | 165.1 / 236.7 / 239.6 |
| `eth_getTransactionByBlockHashAndIndex` | 134.2 / 140.0 / 140.6 | 148.3 / 170.8 / 173.9 | 160.4 / 239.7 / 248.5 | 150.7 / 299.6 / 332.7 |
| `eth_getTransactionByBlockNumberAndIndex` | 130.8 / 139.5 / 140.2 | 131.6 / 138.1 / 138.9 | 135.8 / 140.6 / 140.7 | 132.8 / 139.4 / 140.5 |
| `eth_getTransactionReceipt` | 131.2 / 148.4 / 151.8 | 132.7 / 152.7 / 156.4 | 138.8 / 140.2 / 140.4 | 129.9 / 135.3 / 136.4 |
| `eth_getLogs` | 132.0 / 145.5 / 147.8 | 137.9 / 151.3 / 153.6 | 133.8 / 141.6 / 142.0 | 142.9 / 154.9 / 156.6 |
| `eth_getFilterLogs` | 133.3 / 141.9 / 142.5 | 183.9 / 199.7 / 201.0 | 142.8 / 169.6 / 171.2 | 149.7 / 159.5 / 161.2 |
| `debug_traceTransaction` | 156.4 / 178.2 / 182.4 | 140.8 / 197.8 / 209.0 | 140.2 / 145.2 / 145.6 | 136.3 / 144.7 / 145.5 |
| `debug_traceBlockByNumber` | 1046.7 / 1200.3 / 1237.6 | 527.9 / 842.5 / 858.3 | 995.4 / 1149.6 / 1156.6 | 1104.4 / 1201.6 / 1217.6 |
| `trace_block` | err (`rpc:-32601`) | err (`rpc:-32601`) | err (`rpc:-32601`) | err (`rpc:-32601`) |

## Correctness Golden Snapshots

| Method | 30d | 90d | 180d | 400d |
| --- | --- | --- | --- | --- |
| `eth_feeHistory` | ok (`5bbbd6ec`, 535B) | ok (`dc09ec83`, 518B) | ok (`110b8405`, 539B) | ok (`e3f064b9`, 466B) |
| `eth_getBlockByHash` | ok (`edd9f390`, 15271B) | ok (`5a168252`, 14512B) | ok (`3353dde0`, 29761B) | ok (`2ec169db`, 21736B) |
| `eth_getBlockByNumber` | ok (`edd9f390`, 15271B) | ok (`5a168252`, 14512B) | ok (`3353dde0`, 29761B) | ok (`2ec169db`, 21736B) |
| `eth_getBlockReceipts` | ok (`36b82220`, 857799B) | ok (`1466b36c`, 637347B) | ok (`50c0b876`, 1341165B) | ok (`252eab26`, 1552858B) |
| `eth_getBlockTransactionCountByHash` | ok (`48c692e2`, 6B) | ok (`9f194147`, 6B) | ok (`b0fdea45`, 7B) | ok (`eddb44cd`, 7B) |
| `eth_getBlockTransactionCountByNumber` | ok (`48c692e2`, 6B) | ok (`9f194147`, 6B) | ok (`b0fdea45`, 7B) | ok (`eddb44cd`, 7B) |
| `eth_getBalance` | ok (`2275cc51`, 19B) | ok (`0d579073`, 20B) | ok (`d0c2a665`, 20B) | ok (`b737b43c`, 18B) |
| `eth_getStorageAt` | ok (`69fe5117`, 68B) | ok (`69fe5117`, 68B) | ok (`69fe5117`, 68B) | ok (`69fe5117`, 68B) |
| `eth_getTransactionCount` | ok (`850df984`, 9B) | ok (`b759bed0`, 10B) | ok (`56485342`, 9B) | ok (`b93864b6`, 9B) |
| `eth_getCode` | ok (`de8783be`, 3708B) | ok (`de8783be`, 3708B) | ok (`de8783be`, 3708B) | ok (`de8783be`, 3708B) |
| `eth_call` | ok (`e96ad177`, 68B) | ok (`3f450883`, 68B) | ok (`647cbe97`, 68B) | ok (`3b759f20`, 68B) |
| `eth_simulateV1` | ok (`3d6a25e3`, 1721B) | ok (`5b65becf`, 1721B) | ok (`10dc2eab`, 1721B) | ok (`10534bb0`, 1701B) |
| `eth_getTransactionByHash` | ok (`91c97642`, 901B) | ok (`b3570cdf`, 1228B) | ok (`833c94de`, 904B) | ok (`f4a3e59f`, 870B) |
| `eth_getTransactionByBlockHashAndIndex` | ok (`91c97642`, 901B) | ok (`b3570cdf`, 1228B) | ok (`833c94de`, 904B) | ok (`f4a3e59f`, 870B) |
| `eth_getTransactionByBlockNumberAndIndex` | ok (`91c97642`, 901B) | ok (`b3570cdf`, 1228B) | ok (`833c94de`, 904B) | ok (`f4a3e59f`, 870B) |
| `eth_getTransactionReceipt` | ok (`903ef565`, 3481B) | ok (`2a1f13db`, 3353B) | ok (`08b8b6b0`, 3354B) | ok (`04c0113f`, 1140B) |
| `eth_getLogs` | ok (`deea91e5`, 55730B) | ok (`3f5f71d9`, 25706B) | ok (`cb459dd0`, 12718B) | ok (`6c5bea41`, 13362B) |
| `eth_getFilterLogs` | ok (`deea91e5`, 55730B) | ok (`3f5f71d9`, 25706B) | ok (`cb459dd0`, 12718B) | ok (`6c5bea41`, 13362B) |
| `debug_traceTransaction` | ok (`fdc253cd`, 6187B) | ok (`38b3ae62`, 4229B) | ok (`659acd3b`, 11285B) | ok (`5af79213`, 2178B) |
| `debug_traceBlockByNumber` | ok (`b07f9fa9`, 2476384B) | ok (`df8553ac`, 1850478B) | ok (`8ab98b53`, 4423673B) | ok (`4d59e23b`, 3958204B) |
| `trace_block` | `reference_unsupported` | `reference_unsupported` | `reference_unsupported` | `reference_unsupported` |
