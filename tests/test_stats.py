"""Tests for R-7 percentile calculations, error exclusion, and strict rate limiting."""

from __future__ import annotations

import asyncio
import time

import pytest

from rpc_perf.stats import AsyncRateLimiter, percentile_r7, summarize_latencies


def test_percentile_r7_exact_values() -> None:
    """Verify R-7 linear interpolation against known exact values on 1..1000."""
    values = [float(i) for i in range(1, 1001)]
    assert percentile_r7(values, 50.0) == pytest.approx(500.5), "p50 of 1..1000 must be 500.5"
    assert percentile_r7(values, 90.0) == pytest.approx(900.1), "p90 of 1..1000 must be 900.1"
    assert percentile_r7(values, 95.0) == pytest.approx(950.05), "p95 of 1..1000 must be 950.05"
    assert percentile_r7(values, 99.0) == pytest.approx(990.01), "p99 of 1..1000 must be 990.01"
    assert percentile_r7(values, 99.9) == pytest.approx(999.001), "p999 of 1..1000 must be 999.001"


def test_summarize_latencies_excludes_errors_and_tracks_counts() -> None:
    """Verify errors are excluded from latency percentiles and counted separately."""
    stats = summarize_latencies(
        latencies_ms=[10.0, 20.0, 30.0, 40.0, 50.0],
        error_categories=["timeout", "http:429", "timeout"],
    )
    assert stats["n_total"] == 8, "total count must equal n_ok + n_err"
    assert stats["n_ok"] == 5, "n_ok must equal number of successful samples"
    assert stats["n_err"] == 3, "n_err must equal number of error samples"
    assert stats["error_rate"] == pytest.approx(0.375), "error_rate must be 3/8"
    assert stats["error_breakdown"] == {"http:429": 1, "timeout": 2}, "error breakdown must group by category"
    assert stats["min_ms"] == 10.0, "min_ms must be 10.0"
    assert stats["p50_ms"] == 30.0, "p50_ms must be 30.0"
    assert stats["max_ms"] == 50.0, "max_ms must be 50.0"
    assert stats["p999_statistically_valid"] is False, "n_ok=5 must mark p999_statistically_valid False"


def test_summarize_latencies_all_errors() -> None:
    """Verify all-error buckets emit None percentiles instead of crashing."""
    stats = summarize_latencies(latencies_ms=[], error_categories=["rpc:-32601", "rpc:-32601"])
    assert stats["n_total"] == 2, "total must be 2"
    assert stats["n_ok"] == 0, "n_ok must be 0"
    assert stats["n_err"] == 2, "n_err must be 2"
    assert stats["error_rate"] == 1.0, "error_rate must be 1.0"
    assert stats["p50_ms"] is None, "p50_ms must be None when n_ok == 0"
    assert stats["p999_ms"] is None, "p999_ms must be None when n_ok == 0"


def test_summarize_latencies_marks_p999_valid_at_1000() -> None:
    """Verify p999_statistically_valid becomes True at exactly 1000 successful samples."""
    stats = summarize_latencies([float(i) for i in range(1, 1001)])
    assert stats["n_ok"] == 1000, "n_ok must be 1000"
    assert stats["p999_statistically_valid"] is True, "n_ok=1000 must mark p999_statistically_valid True"


@pytest.mark.asyncio
async def test_async_rate_limiter_enforces_max_rps() -> None:
    """Verify 4 consecutive acquires at 20 rps take at least 3 intervals (~150ms)."""
    limiter = AsyncRateLimiter(max_rps=20.0)
    t0 = time.monotonic()
    for _ in range(4):
        await limiter.acquire()
    elapsed = time.monotonic() - t0
    assert elapsed >= 0.13, f"expected >= 0.13s for 4 paced acquires at 20 rps, got {elapsed:.4f}s"
