"""Latency percentile statistics (R-7 linear interpolation) and strict rate limiting."""

from __future__ import annotations

import asyncio
import math
import time
from collections import Counter
from typing import Any, Sequence


def percentile_r7(sorted_values: Sequence[float], q: float) -> float:
    """Compute the q-th percentile (0 <= q <= 100) using R-7 linear interpolation.

    Matches NumPy's default percentile method. Requires a non-empty sorted sequence.
    """
    if not sorted_values:
        raise ValueError("Cannot compute percentile of an empty sequence.")
    if not (0.0 <= q <= 100.0):
        raise ValueError(f"Percentile q must be in [0, 100], got {q}.")
    n = len(sorted_values)
    if n == 1:
        return float(sorted_values[0])
    pos = (q / 100.0) * (n - 1)
    lo = math.floor(pos)
    hi = math.ceil(pos)
    if lo == hi:
        return float(sorted_values[lo])
    frac = pos - lo
    return float(sorted_values[lo] + frac * (sorted_values[hi] - sorted_values[lo]))


def summarize_latencies(
    latencies_ms: Sequence[float],
    error_categories: Sequence[str] = (),
) -> dict[str, Any]:
    """Compute latency percentiles and error stats from successful samples only.

    Errors (HTTP, transport, timeout, JSON-RPC error) are excluded from latency
    percentiles so fast errors never skew latency downward.
    """
    n_ok = len(latencies_ms)
    n_err = len(error_categories)
    total = n_ok + n_err
    error_rate = round(n_err / total, 6) if total > 0 else 0.0
    error_breakdown = dict(sorted(Counter(error_categories).items()))

    if n_ok == 0:
        return {
            "n_total": total,
            "n_ok": 0,
            "n_err": n_err,
            "error_rate": error_rate,
            "error_breakdown": error_breakdown,
            "min_ms": None,
            "mean_ms": None,
            "p50_ms": None,
            "p90_ms": None,
            "p95_ms": None,
            "p99_ms": None,
            "p999_ms": None,
            "max_ms": None,
            "p999_statistically_valid": False,
        }

    ordered = sorted(float(x) for x in latencies_ms)
    mean_val = sum(ordered) / n_ok

    return {
        "n_total": total,
        "n_ok": n_ok,
        "n_err": n_err,
        "error_rate": error_rate,
        "error_breakdown": error_breakdown,
        "min_ms": round(ordered[0], 2),
        "mean_ms": round(mean_val, 2),
        "p50_ms": round(percentile_r7(ordered, 50.0), 2),
        "p90_ms": round(percentile_r7(ordered, 90.0), 2),
        "p95_ms": round(percentile_r7(ordered, 95.0), 2),
        "p99_ms": round(percentile_r7(ordered, 99.0), 2),
        "p999_ms": round(percentile_r7(ordered, 99.9), 2),
        "max_ms": round(ordered[-1], 2),
        "p999_statistically_valid": n_ok >= 1000,
    }


class AsyncRateLimiter:
    """Strict pacing rate limiter enforcing <= max_rps request dispatches per second.

    Uses a monotonic next-slot schedule with zero burst accumulation so slow RPCs
    never cause a burst above max_rps when they complete.
    """

    def __init__(self, max_rps: float) -> None:
        if max_rps <= 0:
            raise ValueError(f"max_rps must be > 0, got {max_rps}.")
        self._interval = 1.0 / max_rps
        self._lock = asyncio.Lock()
        self._next_slot: float | None = None

    @property
    def interval_s(self) -> float:
        """Minimum seconds between consecutive request dispatches."""
        return self._interval

    async def acquire(self) -> None:
        """Wait until the next rate-limited dispatch slot is available."""
        async with self._lock:
            now = time.monotonic()
            if self._next_slot is None or now >= self._next_slot:
                self._next_slot = now + self._interval
                return
            wait_s = self._next_slot - now
            self._next_slot += self._interval
        await asyncio.sleep(wait_s)
