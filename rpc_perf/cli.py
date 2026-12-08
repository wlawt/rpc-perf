"""Command-line interface for rpc-perf."""

from __future__ import annotations

import argparse
import asyncio
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from rpc_perf.compare import compare_runs, render_baseline_markdown, render_markdown_report
from rpc_perf.config import (
    ALL_METHODS,
    DEFAULT_CONCURRENCY,
    DEFAULT_ENV_PATH,
    DEFAULT_FIXTURES_PATH,
    DEFAULT_HEAVY_TIMEOUT_S,
    DEFAULT_MAX_RPS,
    DEFAULT_POOL_SIZE,
    DEFAULT_XEN_RATIO,
    DEFAULT_REFERENCE_DIR,
    DEFAULT_RUNS_DIR,
    DEFAULT_SAMPLES,
    DEFAULT_SCRIPTS_DIR,
    DEFAULT_TIMEOUT_S,
    REPO_ROOT,
    load_dotenv,
    resolve_rpc_url,
)
from rpc_perf.discover import discover_fixtures
from rpc_perf.export_curl import export_scripts
from rpc_perf.runner import run_suite


def _parse_csv(raw: str | None) -> list[str] | None:
    if not raw:
        return None
    return [item.strip() for item in raw.split(",") if item.strip()]


def _cmd_discover(args: argparse.Namespace) -> int:
    url = resolve_rpc_url("reference")
    data = asyncio.run(
        discover_fixtures(
            reference_url=url,
            output_path=Path(args.output),
            pool_size=args.pool_size,
            xen_ratio=args.xen_ratio,
            max_rps=args.rps,
        )
    )
    print(
        f"Discovered fixtures at anchor block {data['anchor_block']} "
        f"for ages {list(data['ages'].keys())} -> {args.output}"
    )
    return 0


def _cmd_reference(args: argparse.Namespace) -> int:
    url = resolve_rpc_url("reference")
    methods = _parse_csv(args.methods) or list(ALL_METHODS)
    ages = _parse_csv(args.ages)
    result = asyncio.run(
        run_suite(
            target="reference",
            rpc_url=url,
            output_dir=Path(args.output_dir),
            fixtures_path=Path(args.fixtures),
            methods=methods,
            ages=ages,
            samples=args.samples,
            max_rps=args.rps,
            concurrency=args.concurrency,
            timeout_s=args.timeout,
            heavy_timeout_s=args.heavy_timeout,
            correctness_only=args.correctness_only,
            resume=args.resume,
            label="reference",
        )
    )
    report_path = Path(args.output_dir) / "REPORT.md"
    report_path.write_text(render_baseline_markdown(Path(args.output_dir)), encoding="utf-8")
    print(f"Saved reference baseline to {args.output_dir} and {report_path} ({result['meta']['finished_at_utc']})")
    return 0


def _cmd_run(args: argparse.Namespace) -> int:
    url = resolve_rpc_url("candidate")
    methods = _parse_csv(args.methods) or list(ALL_METHODS)
    ages = _parse_csv(args.ages)

    if args.output_dir:
        out_dir = Path(args.output_dir)
    else:
        ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        safe_label = "".join(c if c.isalnum() or c in "-_" else "-" for c in args.label)
        out_dir = DEFAULT_RUNS_DIR / f"{ts}_{safe_label}"

    asyncio.run(
        run_suite(
            target="candidate",
            rpc_url=url,
            output_dir=out_dir,
            fixtures_path=Path(args.fixtures),
            reference_dir=Path(args.reference_dir),
            methods=methods,
            ages=ages,
            samples=args.samples,
            max_rps=args.rps,
            concurrency=args.concurrency,
            timeout_s=args.timeout,
            heavy_timeout_s=args.heavy_timeout,
            correctness_only=args.correctness_only,
            resume=args.resume,
            label=args.label,
        )
    )

    perf_baseline_dir = _resolve_perf_baseline_dir(args.perf_baseline, Path(args.reference_dir))
    comp = compare_runs(
        baseline_dir=perf_baseline_dir,
        candidate_dir=out_dir,
        max_regression_pct=args.max_regression_pct,
        strict_perf=args.strict_perf,
    )
    (out_dir / "comparison.json").write_text(json.dumps(comp, indent=2) + "\n", encoding="utf-8")
    report_md = render_markdown_report(comp)
    (out_dir / "report.md").write_text(report_md, encoding="utf-8")
    print(report_md)
    print(f"Full run artifacts written to: {out_dir}")
    return 0 if comp["passed"] else 1


def _resolve_perf_baseline_dir(perf_baseline: str | None, reference_dir: Path) -> Path:
    """Pick explicit --perf-baseline, else baselines/localhost if captured, else reference_dir."""
    if perf_baseline:
        return Path(perf_baseline)
    local_baseline = REPO_ROOT / "baselines" / "localhost"
    if (local_baseline / "perf.json").exists():
        return local_baseline
    return reference_dir


def _cmd_baseline_local(args: argparse.Namespace) -> int:
    """Capture a named local perf baseline (e.g. baselines/localhost) from CANDIDATE."""
    url = resolve_rpc_url("candidate")
    methods = _parse_csv(args.methods) or list(ALL_METHODS)
    ages = _parse_csv(args.ages)
    out_dir = Path(args.output_dir) if args.output_dir else (REPO_ROOT / "baselines" / args.name)

    result = asyncio.run(
        run_suite(
            target="candidate",
            rpc_url=url,
            output_dir=out_dir,
            fixtures_path=Path(args.fixtures),
            reference_dir=Path(args.reference_dir),
            methods=methods,
            ages=ages,
            samples=args.samples,
            max_rps=args.rps,
            concurrency=args.concurrency,
            timeout_s=args.timeout,
            heavy_timeout_s=args.heavy_timeout,
            correctness_only=False,
            resume=args.resume,
            label=args.name,
        )
    )
    report_path = out_dir / "REPORT.md"
    report_path.write_text(render_baseline_markdown(out_dir), encoding="utf-8")
    print(f"Saved local baseline to {out_dir} and {report_path} ({result['meta']['finished_at_utc']})")
    return 0


def _cmd_compare(args: argparse.Namespace) -> int:
    comp = compare_runs(
        baseline_dir=Path(args.baseline),
        candidate_dir=Path(args.candidate),
        max_regression_pct=args.max_regression_pct,
        strict_perf=args.strict_perf,
    )
    if args.json:
        print(json.dumps(comp, indent=2))
    else:
        print(render_markdown_report(comp))
    return 0 if comp["passed"] else 1


def _cmd_export_scripts(args: argparse.Namespace) -> int:
    curl_path, cast_path = export_scripts(
        fixtures_path=Path(args.fixtures),
        scripts_dir=Path(args.scripts_dir),
    )
    print(f"Generated {curl_path} and {cast_path}")
    return 0


def _cmd_check_secrets(_: argparse.Namespace) -> int:
    """Verify no .env values or internal hostnames appear in git-tracked files."""
    from urllib.parse import urlparse

    dotenv = load_dotenv(DEFAULT_ENV_PATH)
    forbidden_patterns: list[str] = []
    for v in dotenv.values():
        if not v or len(v) <= 8 or v.startswith("http://localhost"):
            continue
        forbidden_patterns.append(v)
        host = urlparse(v).hostname
        if host and host not in ("localhost", "127.0.0.1"):
            forbidden_patterns.append(host)

    tracked = subprocess.check_output(
        ["git", "ls-files"], cwd=REPO_ROOT, text=True
    ).splitlines()

    violations: list[str] = []
    for rel in tracked:
        if rel == ".env" or rel.startswith(".env.") and rel != ".env.sample":
            violations.append(f"Tracked env file: {rel}")
            continue
        p = REPO_ROOT / rel
        if not p.is_file() or p.suffix == ".gz":
            continue
        try:
            content = p.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for pat in forbidden_patterns:
            if pat in content:
                violations.append(f"Forbidden pattern found in {rel}")
                break

    if violations:
        for v in violations:
            print(f"SECRET CHECK FAILED: {v}", file=sys.stderr)
        return 1
    print(f"Secret check passed across {len(tracked)} tracked files.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    """Build the top-level rpc-perf CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="rpc-perf",
        description="Base mainnet read RPC performance & correctness eval suite.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_disc = sub.add_parser("discover", help="Discover pinned 30d/90d/180d/400d fixtures via REFERENCE.")
    p_disc.add_argument("--output", default=str(DEFAULT_FIXTURES_PATH))
    p_disc.add_argument("--pool-size", type=int, default=DEFAULT_POOL_SIZE)
    p_disc.add_argument(
        "--xen-ratio",
        type=float,
        default=DEFAULT_XEN_RATIO,
        help="Fraction of XEN-heavy blocks per age bucket (0.0-1.0, default: 0.5)",
    )
    p_disc.add_argument("--rps", type=float, default=DEFAULT_MAX_RPS)
    p_disc.set_defaults(func=_cmd_discover)

    for name, handler, default_out in (
        ("reference", _cmd_reference, str(DEFAULT_REFERENCE_DIR)),
        ("run", _cmd_run, ""),
    ):
        p = sub.add_parser(
            name,
            help=(
                "Capture REFERENCE baseline (run once)."
                if name == "reference"
                else "Run CANDIDATE eval loop and compare against REFERENCE baseline."
            ),
        )
        p.add_argument("--fixtures", default=str(DEFAULT_FIXTURES_PATH))
        p.add_argument("--output-dir", default=default_out)
        p.add_argument("--methods", default=None, help="Comma-separated subset of RPC methods.")
        p.add_argument("--ages", default=None, help="Comma-separated subset of ages (e.g. 30d,90d).")
        p.add_argument("--samples", type=int, default=DEFAULT_SAMPLES)
        p.add_argument("--rps", type=float, default=DEFAULT_MAX_RPS)
        p.add_argument("--concurrency", type=int, default=DEFAULT_CONCURRENCY)
        p.add_argument("--timeout", type=float, default=DEFAULT_TIMEOUT_S)
        p.add_argument("--heavy-timeout", type=float, default=DEFAULT_HEAVY_TIMEOUT_S)
        p.add_argument("--correctness-only", action="store_true")
        p.add_argument("--resume", action="store_true")
        if name == "run":
            p.add_argument("--label", default="candidate")
            p.add_argument("--reference-dir", default=str(DEFAULT_REFERENCE_DIR))
            p.add_argument("--max-regression-pct", type=float, default=15.0)
            p.add_argument("--strict-perf", action="store_true")
            p.add_argument(
                "--perf-baseline",
                default=None,
                help="Directory for perf comparison (defaults to baselines/localhost if present, else --reference-dir).",
            )
        p.set_defaults(func=handler)

    p_cmp = sub.add_parser("compare", help="Compare baseline and candidate run directories.")
    p_cmp.add_argument("baseline")
    p_cmp.add_argument("candidate")
    p_cmp.add_argument("--max-regression-pct", type=float, default=15.0)
    p_cmp.add_argument("--strict-perf", action="store_true")
    p_cmp.add_argument("--json", action="store_true")
    p_cmp.set_defaults(func=_cmd_compare)

    p_exp = sub.add_parser("export-scripts", help="Generate scripts/curl_examples.sh and scripts/cast_examples.sh.")
    p_exp.add_argument("--fixtures", default=str(DEFAULT_FIXTURES_PATH))
    p_exp.add_argument("--scripts-dir", default=str(DEFAULT_SCRIPTS_DIR))
    p_exp.set_defaults(func=_cmd_export_scripts)

    p_sec = sub.add_parser("check-secrets", help="Verify no .env URLs or internal domains are tracked in git.")
    p_sec.set_defaults(func=_cmd_check_secrets)

    p_loc = sub.add_parser(
        "baseline-local",
        help="Capture a local perf baseline (default: baselines/localhost) from CANDIDATE while checking correctness against REFERENCE.",
    )
    p_loc.add_argument("--name", default="localhost")
    p_loc.add_argument("--fixtures", default=str(DEFAULT_FIXTURES_PATH))
    p_loc.add_argument("--reference-dir", default=str(DEFAULT_REFERENCE_DIR))
    p_loc.add_argument("--output-dir", default="")
    p_loc.add_argument("--methods", default=None, help="Comma-separated subset of RPC methods.")
    p_loc.add_argument("--ages", default=None, help="Comma-separated subset of ages (e.g. 30d,90d).")
    p_loc.add_argument("--samples", type=int, default=DEFAULT_SAMPLES)
    p_loc.add_argument("--rps", type=float, default=DEFAULT_MAX_RPS)
    p_loc.add_argument("--concurrency", type=int, default=DEFAULT_CONCURRENCY)
    p_loc.add_argument("--timeout", type=float, default=DEFAULT_TIMEOUT_S)
    p_loc.add_argument("--heavy-timeout", type=float, default=DEFAULT_HEAVY_TIMEOUT_S)
    p_loc.add_argument("--resume", action="store_true")
    p_loc.set_defaults(func=_cmd_baseline_local)

    return parser


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint."""
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
