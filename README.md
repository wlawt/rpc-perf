# rpc-perf

Performance (`p50`/`p90`/`p95`/`p99`/`p999`) and correctness evaluation suite for Base mainnet read RPCs across historical chain depths (`30d`, `90d`, `180d`, `400d`).

Designed as a reproducible, auditable eval loop so engineers and coding agents can iteratively optimize a `CANDIDATE` RPC implementation and compare correctness and latency against a captured `REFERENCE` baseline.

## Covered Read RPCs (21)

- **Blocks & Fees**: `eth_feeHistory` (`5`/`50`/`256`/`1024` blocks), `eth_getBlockByHash` (`fullTransactions=false/true`), `eth_getBlockByNumber` (`fullTransactions=false/true`), `eth_getBlockReceipts`, `eth_getBlockTransactionCountByHash`, `eth_getBlockTransactionCountByNumber`
- **State**: `eth_getBalance` (`sender`/`alt_sender`/`contract`), `eth_getStorageAt` (`usdc_impl`/`block_contract_slot0`/`usdc_slot0`), `eth_getTransactionCount` (`sender`/`alt_sender`/`contract`), `eth_getCode` (`usdc_proxy`/`block_contract`/`multicall3`)
- **Execution**: `eth_call` (`usdc_total_supply`/`usdc_balance_of`/`multicall3_batch_20`/`uniswap_v3_quote_10eth`/`uniswap_v3_quote_500eth`/`state_override_quote`), `eth_simulateV1` (`single_block_1call`/`single_block_3calls`/`multi_block_3blocks`)
- **Transactions & Receipts**: `eth_getTransactionByHash`, `eth_getTransactionByBlockHashAndIndex`, `eth_getTransactionByBlockNumberAndIndex`, `eth_getTransactionReceipt` (each cycling `default_tx`, `high_gas_tx`, `low_gas_tx`)
- **Logs & Filters**: `eth_getLogs` and `eth_getFilterLogs` (6 variants: `range_1_addr`, `range_10_addr`, `range_25_addr_topic`, `range_20_usdc_transfer`, `range_200_usdc_approval`, `range_5_unfiltered`)
- **Tracing**: `debug_traceTransaction` (`callTracer_low_gas`/`callTracer_high_gas`/`callTracer_top_only`/`prestateTracer`), `debug_traceBlockByNumber` (`callTracer`/`callTracer_top_only`/`prestateTracer`), `trace_block`

Each RPC is tested across 4 pinned historical ages in `fixtures/base_mainnet.json`: **30d**, **90d**, **180d**, and **400d**. Each age bucket uses a **100-block pool spread across ±50,000 blocks** (~28h window), mixing **XEN-heavy blocks** (`cbXEN`/`XENFT` high-gas batch-mint blocks) **with deterministic pseudo-random blocks** (`--xen-ratio 0.5`). Perf runs deterministically shuffle `(block, query_variant)` pairs (up to 600 unique queries per bucket) to minimize OS page-cache, read-ahead, and RPC LRU warming.

## Quick Start

1. Copy `.env.sample` to `.env` and fill in your endpoints (`.env` is gitignored — **never commit internal URLs**):
   ```bash
   cp .env.sample .env
   ```
2. Install dependencies:
   ```bash
   just setup
   ```
3. Run the `CANDIDATE` eval loop and compare against the stored `REFERENCE` baseline:
   ```bash
   # Full eval (default: 1000 samples/bucket, max 5 req/s, resumable)
   just run label=iter1

   # Fast correctness-only check against REFERENCE golden snapshots
   just check-correctness

   # Smaller sample run for rapid iteration
   just run label=iter1-quick samples=50 rps=5
   ```

### Localhost vs Remote HTTP Baselines

- **Correctness** always compares against `baselines/reference/correctness.json` (transport-independent).
- **Perf** depends on transport (remote HTTP includes WAN RTT; `localhost:8545` is loopback). Before optimizing a local node, capture an unmodified localhost baseline once:
  ```bash
  just baseline-local samples=1000 rps=5
  ```
  This writes `baselines/localhost/` (including `REPORT.md`). Once present, `just run label=iter1` automatically compares perf against `baselines/localhost/` while checking correctness against `baselines/reference/`. Override with `perf_baseline=baselines/reference` anytime.

## Repository Layout

```text
.env.sample                 # REFERENCE and CANDIDATE placeholders
fixtures/base_mainnet.json  # Pinned public on-chain fixtures at 30d/90d/180d/400d
baselines/reference/
  REPORT.md                 # Human-readable Markdown summary (UTC + EST)
  meta.json                 # Run metadata (never stores endpoint URLs)
  correctness.json          # Canonical SHA-256 digests + inline payloads (<=32 KiB)
  payloads/*.json.gz        # Deterministic gzipped payloads for large receipts/traces
  perf.json                 # Baseline latency stats & raw ms arrays
scripts/
  curl_examples.sh          # Runnable curl commands for all 21 RPCs x 4 ages
  cast_examples.sh          # Runnable cast rpc commands for all 21 RPCs x 4 ages
rpc_perf/                   # Python eval runner, comparator, normalizer, CLI
runs/                       # Local candidate eval outputs (gitignored by default)
tests/                      # Unit tests (stats, correctness, compare, safety)
```

## Reference Baseline

`REFERENCE` only needs to be run once; its results are stored in `baselines/reference/` and summarized in [`baselines/reference/REPORT.md`](baselines/reference/REPORT.md).

- The committed `REFERENCE` HTTP baseline includes **all per-variant correctness golden snapshots** (21 RPCs × 4 ages × all variants) plus an initial varied perf snapshot summarized in [`baselines/reference/REPORT.md`](baselines/reference/REPORT.md).
- To capture the full 1,000-sample/bucket perf baseline (at max 5 req/s, crash-safe and resumable):
  ```bash
  just reference samples=1000 rps=5 concurrency=5
  ```
- To inspect or reproduce any individual `(method, age)` call with `curl` or `cast`:
  ```bash
  ./scripts/curl_examples.sh candidate eth_call 90d uniswap_v3_quote_500eth
  ./scripts/cast_examples.sh candidate eth_getLogs 180d range_200_usdc_approval
  ```

## Agent Eval Loop

Every `rpc-perf run` writes a self-contained directory under `runs/<timestamp>_<label>/` containing:
- `correctness.json` — per-(method, age) exact match status and structured field-level diffs
- `perf.json` — R-7 `p50`/`p90`/`p95`/`p99`/`p999`, error breakdown, and raw latencies
- `comparison.json` — machine-readable delta vs `baselines/reference/`
- `report.md` — concise Markdown diff table

Compare any two runs (e.g. `baselines/reference` vs a candidate run, or two candidate iterations):
```bash
just compare baselines/reference runs/<timestamp>_<label>
```

Exit code is `0` on pass and `1` on any correctness mismatch or `p95` latency regression exceeding `--max-regression-pct` (default `15%`, warn-only when baseline is provisional `< 100` samples unless `--strict-perf` is set).

## Safety & Verification

- Endpoint URLs from `.env` are **never** written to fixtures, baselines, reports, or error logs (all `httpx` exceptions and RPC errors are scrubbed).
- Run `just check-secrets` before committing to verify no `.env` values or internal domains exist in tracked files.
- Run `just test` to execute the unit test suite.
