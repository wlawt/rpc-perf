"""Audit and compare baseline vs candidate performance and correctness runs."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def _pct_delta(base: float | None, cand: float | None) -> float | None:
    if base is None or cand is None or base == 0:
        return None
    return round(((cand - base) / base) * 100.0, 2)


def _fmt_ms(val: float | None) -> str:
    return "-" if val is None else f"{val:.1f}"


def _fmt_delta(delta: float | None) -> str:
    if delta is None:
        return "-"
    sign = "+" if delta > 0 else ""
    return f"{sign}{delta:.1f}%"


def compare_runs(
    baseline_dir: Path,
    candidate_dir: Path,
    max_regression_pct: float = 15.0,
    strict_perf: bool = False,
) -> dict[str, Any]:
    """Compare two run directories and return a structured audit report."""
    base_meta = _read_json(baseline_dir / "meta.json")
    cand_meta = _read_json(candidate_dir / "meta.json")
    base_perf = _read_json(baseline_dir / "perf.json")
    cand_perf = _read_json(candidate_dir / "perf.json")
    cand_corr = _read_json(candidate_dir / "correctness.json")

    warnings: list[str] = []
    if (
        base_meta
        and cand_meta
        and base_meta.get("fixture_sha256") != cand_meta.get("fixture_sha256")
    ):
        warnings.append(
            "Fixture SHA-256 mismatch between baseline and candidate; results may not be directly comparable."
        )

    base_samples = (base_meta or {}).get("samples_per_bucket", 0)
    cand_samples = (cand_meta or {}).get("samples_per_bucket", 0)
    provisional_perf = base_samples < 100 or cand_samples < 100
    if base_samples != cand_samples:
        warnings.append(
            f"Sample size mismatch: baseline={base_samples}/bucket vs candidate={cand_samples}/bucket."
        )
    if provisional_perf:
        warnings.append(
            f"Provisional perf comparison (baseline={base_samples}, candidate={cand_samples} < 100/bucket); "
            "tail percentiles (p99/p999) are high-variance until >=1000 samples/bucket are captured."
        )

    # 1. Correctness audit
    correctness_failures: list[dict[str, Any]] = []
    correctness_total = 0
    correctness_passed = 0
    for method, age_map in (cand_corr or {}).get("results", {}).items():
        for age_key, entry in age_map.items():
            variants_map = entry.get("variants") if isinstance(entry, dict) else None
            if isinstance(variants_map, dict):
                for variant_name, v_entry in variants_map.items():
                    correctness_total += 1
                    if v_entry.get("match") is True:
                        correctness_passed += 1
                    else:
                        correctness_failures.append(
                            {
                                "method": method,
                                "age": age_key,
                                "variant": variant_name,
                                "status": v_entry.get("status"),
                                "error_category": v_entry.get("error_category"),
                                "diffs_count": len(v_entry.get("diffs", [])),
                            }
                        )
            else:
                correctness_total += 1
                if entry.get("match") is True:
                    correctness_passed += 1
                else:
                    correctness_failures.append(
                        {
                            "method": method,
                            "age": age_key,
                            "variant": "default",
                            "status": entry.get("status"),
                            "error_category": entry.get("error_category"),
                            "diffs_count": len(entry.get("diffs", [])),
                        }
                    )

    # 2. Perf audit per method and per (method, age)
    method_comparisons: dict[str, Any] = {}
    bucket_comparisons: dict[str, dict[str, Any]] = {}
    perf_regressions: list[dict[str, Any]] = []

    base_by_method = (base_perf or {}).get("by_method", {})
    cand_by_method = (cand_perf or {}).get("by_method", {})
    all_methods = sorted(set(base_by_method.keys()) | set(cand_by_method.keys()))

    for method in all_methods:
        b = base_by_method.get(method, {})
        c = cand_by_method.get(method, {})
        row = {
            "baseline_n_ok": b.get("n_ok", 0),
            "candidate_n_ok": c.get("n_ok", 0),
            "baseline_err_rate": b.get("error_rate", 0.0),
            "candidate_err_rate": c.get("error_rate", 0.0),
        }
        for pct in ("p50_ms", "p90_ms", "p95_ms", "p99_ms", "p999_ms"):
            b_val = b.get(pct)
            c_val = c.get(pct)
            delta = _pct_delta(b_val, c_val)
            row[f"baseline_{pct}"] = b_val
            row[f"candidate_{pct}"] = c_val
            row[f"delta_{pct}_pct"] = delta
        method_comparisons[method] = row

        p95_delta = row.get("delta_p95_ms_pct")
        if p95_delta is not None and p95_delta > max_regression_pct:
            perf_regressions.append(
                {
                    "method": method,
                    "metric": "p95_ms",
                    "baseline_ms": row["baseline_p95_ms"],
                    "candidate_ms": row["candidate_p95_ms"],
                    "delta_pct": p95_delta,
                }
            )

    base_buckets = (base_perf or {}).get("buckets", {})
    cand_buckets = (cand_perf or {}).get("buckets", {})
    for method in all_methods:
        b_ages = base_buckets.get(method, {})
        c_ages = cand_buckets.get(method, {})
        age_keys = sorted(set(b_ages.keys()) | set(c_ages.keys()))
        if not age_keys:
            continue
        bucket_comparisons[method] = {}
        for age_key in age_keys:
            b = b_ages.get(age_key, {})
            c = c_ages.get(age_key, {})
            b_row: dict[str, Any] = {
                "baseline_n_ok": b.get("n_ok", 0),
                "candidate_n_ok": c.get("n_ok", 0),
            }
            for pct in ("p50_ms", "p90_ms", "p95_ms", "p99_ms", "p999_ms"):
                b_row[f"baseline_{pct}"] = b.get(pct)
                b_row[f"candidate_{pct}"] = c.get(pct)
                b_row[f"delta_{pct}_pct"] = _pct_delta(b.get(pct), c.get(pct))
            bucket_comparisons[method][age_key] = b_row

    perf_gate_failed = bool(perf_regressions) and (strict_perf or not provisional_perf)
    passed = (len(correctness_failures) == 0) and (not perf_gate_failed)

    return {
        "passed": passed,
        "baseline_label": (base_meta or {}).get("label", baseline_dir.name),
        "candidate_label": (cand_meta or {}).get("label", candidate_dir.name),
        "correctness_passed": correctness_passed,
        "correctness_total": correctness_total,
        "correctness_failures": correctness_failures,
        "perf_regressions": perf_regressions,
        "max_regression_pct": max_regression_pct,
        "provisional_perf": provisional_perf,
        "warnings": warnings,
        "by_method": method_comparisons,
        "by_bucket": bucket_comparisons,
    }


def render_markdown_report(comparison: dict[str, Any]) -> str:
    """Render a concise Markdown audit report suitable for humans and coding agents."""
    lines: list[str] = []
    status_str = "PASS" if comparison["passed"] else "FAIL"
    lines.append(f"# RPC Eval Comparison Report ({status_str})")
    lines.append("")
    lines.append(
        f"- **Comparison**: `{comparison.get('baseline_label', 'baseline')}` → `{comparison.get('candidate_label', 'candidate')}`"
    )
    lines.append(
        f"- **Correctness**: {comparison['correctness_passed']}/{comparison['correctness_total']} passed"
    )
    lines.append(
        f"- **Perf regressions (> {comparison['max_regression_pct']}%)**: {len(comparison['perf_regressions'])}"
    )
    if comparison["warnings"]:
        lines.append("")
        lines.append("## Warnings")
        for w in comparison["warnings"]:
            lines.append(f"- {w}")

    if comparison["correctness_failures"]:
        lines.append("")
        lines.append("## Correctness Failures")
        lines.append("| Method | Age | Variant | Status | Error | Diffs |")
        lines.append("| --- | --- | --- | --- | --- | --- |")
        for f in comparison["correctness_failures"]:
            lines.append(
                f"| `{f['method']}` | {f['age']} | `{f.get('variant', 'default')}` | `{f['status']}` | `{f.get('error_category') or '-'}` | {f['diffs_count']} |"
            )

    if comparison["by_method"]:
        lines.append("")
        lines.append("## Latency Summary by Method (ms)")
        lines.append(
            "| Method | p50 (base → cand) | p90 (base → cand) | p95 (base → cand, Δ) | p99 (base → cand) | p999 (base → cand) |"
        )
        lines.append("| --- | --- | --- | --- | --- | --- |")
        for method, r in comparison["by_method"].items():
            lines.append(
                f"| `{method}` | "
                f"{_fmt_ms(r['baseline_p50_ms'])} → {_fmt_ms(r['candidate_p50_ms'])} | "
                f"{_fmt_ms(r['baseline_p90_ms'])} → {_fmt_ms(r['candidate_p90_ms'])} | "
                f"{_fmt_ms(r['baseline_p95_ms'])} → {_fmt_ms(r['candidate_p95_ms'])} ({_fmt_delta(r['delta_p95_ms_pct'])}) | "
                f"{_fmt_ms(r['baseline_p99_ms'])} → {_fmt_ms(r['candidate_p99_ms'])} | "
                f"{_fmt_ms(r['baseline_p999_ms'])} → {_fmt_ms(r['candidate_p999_ms'])} |"
            )

    lines.append("")
    return "\n".join(lines)

def render_baseline_markdown(run_dir: Path) -> str:
    """Render a human-readable Markdown summary for a captured baseline run."""
    meta = _read_json(run_dir / "meta.json") or {}
    perf = _read_json(run_dir / "perf.json") or {}
    corr = _read_json(run_dir / "correctness.json") or {}

    lines: list[str] = []
    label = meta.get("label", meta.get("target", "baseline"))
    lines.append(f"# Base Read RPC Baseline Report (`{label}`)")
    lines.append("")
    lines.append("## Run Metadata")
    lines.append("")
    lines.append(f"- **Captured (UTC)**: `{meta.get('finished_at_utc', '-')}`")
    lines.append(f"- **Captured (EST)**: `{meta.get('finished_at_est', '-')}`")
    lines.append(f"- **Fixture SHA-256**: `{str(meta.get('fixture_sha256', '-'))[:16]}`")
    lines.append(f"- **Samples per (method, age) bucket**: `{meta.get('samples_per_bucket', 0)}`")
    lines.append(f"- **Max RPS**: `{meta.get('max_rps', '-')}` (concurrency: `{meta.get('concurrency', '-')}`)")
    lines.append(f"- **HTTP version**: `{meta.get('http_version') or '-'}`")
    if int(meta.get("samples_per_bucket", 0)) < 1000:
        lines.append(
            "- **Note**: Provisional sample size (`< 1000`/bucket). Run `just reference` (1000 samples/bucket at max 5 req/s) for statistically grounded `p999`."
        )

    # 1. Latency summary by method
    by_method = perf.get("by_method", {})
    if by_method:
        lines.append("")
        lines.append("## Latency Summary by Method (ms)")
        lines.append("")
        lines.append("| Method | n_ok | err% | min | p50 | p90 | p95 | p99 | p999 | max |")
        lines.append("| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
        for method, s in by_method.items():
            err_pct = f"{s.get('error_rate', 0.0) * 100:.1f}%"
            lines.append(
                f"| `{method}` | {s.get('n_ok', 0)} | {err_pct} | "
                f"{_fmt_ms(s.get('min_ms'))} | {_fmt_ms(s.get('p50_ms'))} | "
                f"{_fmt_ms(s.get('p90_ms'))} | {_fmt_ms(s.get('p95_ms'))} | "
                f"{_fmt_ms(s.get('p99_ms'))} | {_fmt_ms(s.get('p999_ms'))} | "
                f"{_fmt_ms(s.get('max_ms'))} |"
            )

    # 2. Latency breakdown by age (30d / 90d / 180d / 400d)
    buckets = perf.get("buckets", {})
    ages = meta.get("ages", ["30d", "90d", "180d", "400d"])
    if buckets:
        lines.append("")
        lines.append("## Latency by Historical Age (p50 / p95 / p999 ms)")
        lines.append("")
        header = "| Method | " + " | ".join(ages) + " |"
        sep = "| --- | " + " | ".join(["---"] * len(ages)) + " |"
        lines.append(header)
        lines.append(sep)
        for method, age_map in buckets.items():
            cells = []
            for age in ages:
                b = age_map.get(age, {})
                if b.get("n_ok", 0) == 0:
                    errs = ",".join(b.get("error_breakdown", {}).keys()) or "err"
                    cells.append(f"err (`{errs}`)")
                else:
                    cells.append(
                        f"{_fmt_ms(b.get('p50_ms'))} / {_fmt_ms(b.get('p95_ms'))} / {_fmt_ms(b.get('p999_ms'))}"
                    )
            lines.append(f"| `{method}` | " + " | ".join(cells) + " |")

    # 3. Latency breakdown by method & query variant (for multi-variant RPCs)
    by_method_variant = perf.get("by_method_variant", {})
    multi_variants = [
        (method, vmap) for method, vmap in by_method_variant.items() if len(vmap) > 1
    ]
    if multi_variants:
        lines.append("")
        lines.append("## Latency by Method & Query Variant (ms)")
        lines.append("")
        lines.append("| Method | Variant | n_ok | err% | p50 | p95 | p999 | max |")
        lines.append("| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |")
        for method, vmap in multi_variants:
            for variant, vs in vmap.items():
                err_pct = f"{vs.get('error_rate', 0.0) * 100:.1f}%"
                lines.append(
                    f"| `{method}` | `{variant}` | {vs.get('n_ok', 0)} | {err_pct} | "
                    f"{_fmt_ms(vs.get('p50_ms'))} | {_fmt_ms(vs.get('p95_ms'))} | "
                    f"{_fmt_ms(vs.get('p999_ms'))} | {_fmt_ms(vs.get('max_ms'))} |"
                )

    # 4. Correctness golden snapshot summary
    corr_results = corr.get("results", {})
    if corr_results:
        lines.append("")
        lines.append("## Correctness Golden Snapshots")
        lines.append("")
        header = "| Method | " + " | ".join(ages) + " |"
        sep = "| --- | " + " | ".join(["---"] * len(ages)) + " |"
        lines.append(header)
        lines.append(sep)
        for method, age_map in corr_results.items():
            cells = []
            for age in ages:
                e = age_map.get(age, {})
                st = e.get("status", "-")
                v_total = e.get("variants_total")
                v_ok = e.get("variants_ok")
                if isinstance(v_total, int) and v_total > 1:
                    if st == "ok":
                        cells.append(f"ok ({v_ok}/{v_total} variants)")
                    else:
                        cells.append(f"`{st}` ({v_ok}/{v_total})")
                elif st == "ok":
                    sha = str(e.get("sha256", ""))[:8]
                    sz = e.get("canonical_bytes", 0)
                    cells.append(f"ok (`{sha}`, {sz}B)")
                else:
                    cells.append(f"`{st}`")
            lines.append(f"| `{method}` | " + " | ".join(cells) + " |")

    lines.append("")
    return "\n".join(lines)


def _read_json(path: Path) -> dict[str, Any] | None:
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))
