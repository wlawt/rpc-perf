set dotenv-load := false

# Install project and dev dependencies into .venv
setup:
    uv sync --extra dev

# Run unit tests
test:
    uv run pytest -v

# Discover deterministic historical fixtures at 30d, 90d, 180d, 400d using REFERENCE
discover pool="100" xen_ratio="0.5" rps="5":
    uv run rpc-perf discover --pool-size {{pool}} --xen-ratio {{xen_ratio}} --rps {{rps}}

# Capture REFERENCE correctness + perf baseline (defaults: 1000 samples/bucket, max 5 req/s)
reference samples="1000" rps="5" concurrency="5":
    uv run rpc-perf reference --samples {{samples}} --rps {{rps}} --concurrency {{concurrency}} --resume

# Capture REFERENCE correctness golden snapshots only (fast, 1 call per fixture)
reference-correctness rps="5":
    uv run rpc-perf reference --correctness-only --rps {{rps}}

# Capture unmodified local CANDIDATE perf baseline (saved to baselines/localhost/)
baseline-local samples="1000" rps="5" concurrency="5" name="localhost":
    uv run rpc-perf baseline-local --name {{name}} --samples {{samples}} --rps {{rps}} --concurrency {{concurrency}} --resume

# Run CANDIDATE eval loop (correctness vs REFERENCE, perf vs baselines/localhost if present else REFERENCE)
run label="candidate" samples="1000" rps="5" concurrency="5" perf_baseline="":
    uv run rpc-perf run --label {{label}} --samples {{samples}} --rps {{rps}} --concurrency {{concurrency}} {{ if perf_baseline != "" { "--perf-baseline " + perf_baseline } else { "" } }} --resume

# Quick correctness-only check against CANDIDATE
check-correctness rps="5":
    uv run rpc-perf run --label correctness-check --correctness-only --rps {{rps}}

# Compare two run directories (e.g. baselines/reference vs runs/<run>)
compare baseline="baselines/reference" candidate="":
    uv run rpc-perf compare {{baseline}} {{candidate}}

# Regenerate runnable curl and cast scripts from fixtures/base_mainnet.json
export-scripts:
    uv run rpc-perf export-scripts

# Verify no secrets or .env URLs exist in git-tracked files
check-secrets:
    uv run rpc-perf check-secrets
