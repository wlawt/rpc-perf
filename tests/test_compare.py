"""Tests for baseline vs candidate comparison and regression gating."""

from __future__ import annotations

import json
from pathlib import Path

from rpc_perf.compare import compare_runs, render_markdown_report


def _write_run(
    run_dir: Path,
    *,
    samples: int,
    p95_ms: float,
    correctness_match: bool = True,
) -> None:
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "meta.json").write_text(
        json.dumps({"fixture_sha256": "abc123", "samples_per_bucket": samples}),
        encoding="utf-8",
    )
    (run_dir / "perf.json").write_text(
        json.dumps(
            {
                "by_method": {
                    "eth_call": {
                        "n_ok": samples,
                        "error_rate": 0.0,
                        "p50_ms": p95_ms * 0.5,
                        "p90_ms": p95_ms * 0.9,
                        "p95_ms": p95_ms,
                        "p99_ms": p95_ms * 1.1,
                        "p999_ms": p95_ms * 1.2,
                    }
                },
                "buckets": {},
            }
        ),
        encoding="utf-8",
    )
    (run_dir / "correctness.json").write_text(
        json.dumps(
            {
                "results": {
                    "eth_call": {
                        "30d": {
                            "match": correctness_match,
                            "status": "exact_match" if correctness_match else "mismatch",
                            "diffs": [] if correctness_match else [{"path": "$", "kind": "value_mismatch"}],
                        }
                    }
                }
            }
        ),
        encoding="utf-8",
    )


def test_compare_fails_on_correctness_mismatch(tmp_path: Path) -> None:
    """Verify any correctness mismatch fails comparison even when latency improves."""
    base = tmp_path / "base"
    cand = tmp_path / "cand"
    _write_run(base, samples=1000, p95_ms=100.0, correctness_match=True)
    _write_run(cand, samples=1000, p95_ms=50.0, correctness_match=False)

    comp = compare_runs(base, cand, max_regression_pct=15.0)
    assert comp["passed"] is False, "correctness mismatch must fail comparison"
    assert comp["correctness_passed"] == 0, "expected 0 passed correctness checks"
    assert comp["correctness_total"] == 1, "expected 1 total correctness check"
    assert len(comp["correctness_failures"]) == 1, "expected 1 correctness failure entry"


def test_compare_fails_on_perf_regression_when_samples_adequate(tmp_path: Path) -> None:
    """Verify >15% p95 regression fails comparison when both runs have >=100 samples."""
    base = tmp_path / "base"
    cand = tmp_path / "cand"
    _write_run(base, samples=1000, p95_ms=100.0)
    _write_run(cand, samples=1000, p95_ms=125.0)

    comp = compare_runs(base, cand, max_regression_pct=15.0)
    assert comp["passed"] is False, "25% p95 regression with 1000 samples must fail"
    assert comp["provisional_perf"] is False, "1000 samples must not be marked provisional"
    assert len(comp["perf_regressions"]) == 1, "expected exactly 1 perf regression"
    assert comp["perf_regressions"][0]["delta_pct"] == 25.0, "expected exact 25.0% delta"


def test_compare_warns_on_provisional_baseline_without_hard_failing_perf(tmp_path: Path) -> None:
    """Verify low-N provisional baseline warns instead of hard-failing unless strict_perf=True."""
    base = tmp_path / "base"
    cand = tmp_path / "cand"
    _write_run(base, samples=5, p95_ms=100.0)
    _write_run(cand, samples=5, p95_ms=130.0)

    comp = compare_runs(base, cand, max_regression_pct=15.0, strict_perf=False)
    assert comp["provisional_perf"] is True, "5 samples must be marked provisional"
    assert comp["passed"] is True, "provisional perf regression must warn without hard-failing"
    assert len(comp["warnings"]) >= 1, "must emit provisional sample-size warning"

    comp_strict = compare_runs(base, cand, max_regression_pct=15.0, strict_perf=True)
    assert comp_strict["passed"] is False, "strict_perf=True must fail even on provisional baseline"

    md = render_markdown_report(comp)
    assert "eth_call" in md, "markdown report must include method name"
    assert "+30.0%" in md, "markdown report must include exact delta percentage"
    assert comp["baseline_label"] == "base", "baseline_label must fall back to directory name"
    assert comp["candidate_label"] == "cand", "candidate_label must fall back to directory name"
    assert "`base` → `cand`" in md, "markdown report must display baseline -> candidate labels"


def test_compare_reports_v2_variant_correctness_failures(tmp_path: Path) -> None:
    """Verify v2 per-variant correctness entries are audited individually."""
    base = tmp_path / "base"
    cand = tmp_path / "cand"
    _write_run(base, samples=1000, p95_ms=100.0)
    _write_run(cand, samples=1000, p95_ms=95.0)
    (cand / "correctness.json").write_text(
        json.dumps(
            {
                "schema_version": 2,
                "results": {
                    "eth_getLogs": {
                        "30d": {
                            "match": False,
                            "status": "variant_mismatch",
                            "variants_passed": 1,
                            "variants_total": 2,
                            "variants": {
                                "range_1_addr": {"match": True, "status": "exact_match"},
                                "range_200_usdc_approval": {
                                    "match": False,
                                    "status": "mismatch",
                                    "diffs": [{"path": "$[0]", "kind": "value_mismatch"}],
                                },
                            },
                        }
                    }
                },
            }
        ),
        encoding="utf-8",
    )
    comp = compare_runs(base, cand)
    assert comp["passed"] is False, "single variant mismatch must fail comparison"
    assert comp["correctness_passed"] == 1, "expected 1 passing variant"
    assert comp["correctness_total"] == 2, "expected 2 total variants"
    assert comp["correctness_failures"][0]["variant"] == "range_200_usdc_approval", (
        "failure entry must name the failing variant"
    )
    md = render_markdown_report(comp)
    assert "range_200_usdc_approval" in md, "markdown report must include failing variant name"
