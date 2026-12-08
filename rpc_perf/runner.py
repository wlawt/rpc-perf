"""Execution engine for REFERENCE baseline capture and CANDIDATE eval runs."""

from __future__ import annotations

import asyncio
import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Sequence

from rpc_perf.client import RpcCallResult, RpcClient
from rpc_perf.config import (
    ALL_METHODS,
    DEFAULT_CONCURRENCY,
    DEFAULT_FIXTURES_PATH,
    DEFAULT_HEAVY_TIMEOUT_S,
    DEFAULT_MAX_RPS,
    DEFAULT_REFERENCE_DIR,
    DEFAULT_SAMPLES,
    DEFAULT_TIMEOUT_S,
    INLINE_PAYLOAD_MAX_BYTES,
    MAX_GZIP_PAYLOAD_BYTES,
)
from rpc_perf.correctness import (
    canonical_sha256,
    diff_json,
    load_gzipped_payload,
    normalize_rpc_value,
    save_gzipped_payload,
    validate_trace_block_schema,
)
from rpc_perf.discover import load_fixtures
from rpc_perf.methods import build_rpc_params, get_method_variants
from rpc_perf.stats import summarize_latencies

EST = timezone(timedelta(hours=-5))


def _atomic_write_json(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n", encoding="utf-8")
    tmp.replace(path)


def _now_timestamps() -> tuple[str, str]:
    now_utc = datetime.now(timezone.utc)
    now_est = now_utc.astimezone(EST)
    return (
        now_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
        now_est.strftime("%Y-%m-%dT%H:%M:%S-05:00"),
    )


async def _invoke_method(
    client: RpcClient,
    method: str,
    sample: dict[str, Any],
    variant: str | None = None,
) -> RpcCallResult:
    params = build_rpc_params(method, sample, variant=variant)
    if method == "eth_getFilterLogs":
        return await client.call_filter_logs(params[0])
    return await client.call(method, params)


def _load_reference_payload(
    ref_dir: Path,
    ref_entry: dict[str, Any],
) -> Any | None:
    if "canonical_result" in ref_entry:
        return ref_entry["canonical_result"]
    payload_rel = ref_entry.get("payload_file")
    if payload_rel:
        payload_path = ref_dir / payload_rel
        if payload_path.exists():
            return load_gzipped_payload(payload_path)
    return None


def _compare_against_reference(
    method: str,
    age_key: str,
    res: RpcCallResult,
    ref_entry: dict[str, Any] | None,
    ref_dir: Path,
    eth_get_logs_ref: dict[str, Any] | None,
) -> dict[str, Any]:
    """Compare a single candidate correctness response against the reference golden entry."""
    if ref_entry is None:
        return {"match": False, "status": "missing_reference"}

    ref_status = ref_entry.get("status")

    # Case 1: Reference does not support method (e.g. trace_block -> -32601)
    if ref_status == "reference_unsupported":
        if not res.ok:
            if res.rpc_error_code == -32601:
                return {"match": True, "status": "both_unsupported"}
            return {
                "match": False,
                "status": "candidate_error",
                "error_category": res.error_category,
                "rpc_error_code": res.rpc_error_code,
            }
        if method == "trace_block":
            valid, detail = validate_trace_block_schema(res.result)
            digest, size = canonical_sha256(method, res.result)
            return {
                "match": valid,
                "status": "schema_valid_reference_unsupported" if valid else "schema_invalid",
                "detail": detail,
                "sha256": digest,
                "canonical_bytes": size,
            }
        digest, size = canonical_sha256(method, res.result)
        return {
            "match": True,
            "status": "reference_unsupported_candidate_ok",
            "sha256": digest,
            "canonical_bytes": size,
        }

    # Case 2: Reference stateful filter dropped behind load balancer -> compare candidate vs eth_getLogs oracle
    if ref_status == "stateful_filter_dropped":
        if not res.ok:
            return {
                "match": False,
                "status": "candidate_filter_error",
                "error_category": res.error_category,
                "rpc_error_code": res.rpc_error_code,
                "rpc_error_message": res.rpc_error_message,
            }
        cand_norm = normalize_rpc_value(method, res.result)
        cand_sha, cand_bytes = canonical_sha256(method, res.result)
        oracle_sha = eth_get_logs_ref.get("sha256") if eth_get_logs_ref else None
        if oracle_sha and cand_sha == oracle_sha:
            return {
                "match": True,
                "status": "matched_via_eth_getLogs_oracle",
                "sha256": cand_sha,
                "canonical_bytes": cand_bytes,
            }
        oracle_payload = (
            _load_reference_payload(ref_dir, eth_get_logs_ref) if eth_get_logs_ref else None
        )
        diffs = diff_json(oracle_payload, cand_norm) if oracle_payload is not None else []
        return {
            "match": False,
            "status": "mismatch_vs_eth_getLogs_oracle",
            "expected_sha256": oracle_sha,
            "actual_sha256": cand_sha,
            "diffs": diffs,
        }

    # Case 3: Standard golden match
    if ref_status != "ok":
        return {"match": False, "status": f"reference_not_ok:{ref_status}"}

    if not res.ok:
        return {
            "match": False,
            "status": "candidate_error",
            "error_category": res.error_category,
            "rpc_error_code": res.rpc_error_code,
            "rpc_error_message": res.rpc_error_message,
        }

    cand_norm = normalize_rpc_value(method, res.result)
    cand_sha, cand_bytes = canonical_sha256(method, res.result)
    ref_sha = ref_entry.get("sha256")
    if cand_sha == ref_sha:
        return {
            "match": True,
            "status": "exact_match",
            "sha256": cand_sha,
            "canonical_bytes": cand_bytes,
        }

    ref_payload = _load_reference_payload(ref_dir, ref_entry)
    diffs = diff_json(ref_payload, cand_norm) if ref_payload is not None else []
    return {
        "match": False,
        "status": "mismatch",
        "expected_sha256": ref_sha,
        "actual_sha256": cand_sha,
        "diffs": diffs,
    }


async def run_suite(
    *,
    target: str,
    rpc_url: str,
    output_dir: Path,
    fixtures_path: Path = DEFAULT_FIXTURES_PATH,
    reference_dir: Path = DEFAULT_REFERENCE_DIR,
    methods: Sequence[str] = ALL_METHODS,
    ages: Sequence[str] | None = None,
    samples: int = DEFAULT_SAMPLES,
    max_rps: float = DEFAULT_MAX_RPS,
    concurrency: int = DEFAULT_CONCURRENCY,
    timeout_s: float = DEFAULT_TIMEOUT_S,
    heavy_timeout_s: float = DEFAULT_HEAVY_TIMEOUT_S,
    correctness_only: bool = False,
    resume: bool = False,
    label: str | None = None,
) -> dict[str, Any]:
    """Run correctness and (optionally) latency benchmarks for reference or candidate."""
    fixtures, fixture_sha = load_fixtures(fixtures_path)
    age_keys = list(ages) if ages else list(fixtures["ages"].keys())

    output_dir.mkdir(parents=True, exist_ok=True)
    correctness_path = output_dir / "correctness.json"
    perf_path = output_dir / "perf.json"
    meta_path = output_dir / "meta.json"

    ref_correctness: dict[str, Any] = {}
    if target == "candidate":
        ref_corr_file = reference_dir / "correctness.json"
        if ref_corr_file.exists():
            ref_correctness = json.loads(ref_corr_file.read_text(encoding="utf-8")).get(
                "results", {}
            )

    # Load existing state when resuming compatible runs
    correctness_results: dict[str, dict[str, Any]] = {}
    if resume and correctness_path.exists():
        existing_corr = json.loads(correctness_path.read_text(encoding="utf-8"))
        if existing_corr.get("fixture_sha256") == fixture_sha:
            correctness_results = existing_corr.get("results", {})

    perf_buckets: dict[str, dict[str, Any]] = {}
    if resume and perf_path.exists() and not correctness_only:
        existing_perf = json.loads(perf_path.read_text(encoding="utf-8"))
        if (
            existing_perf.get("fixture_sha256") == fixture_sha
            and existing_perf.get("samples_per_bucket") == samples
        ):
            perf_buckets = existing_perf.get("buckets", {})

    started_utc, started_est = _now_timestamps()
    http_version: str | None = None

    async with RpcClient(
        rpc_url,
        max_rps=max_rps,
        timeout_s=timeout_s,
        heavy_timeout_s=heavy_timeout_s,
        max_connections=max(concurrency * 2, 10),
    ) as client:
        http_version = await client.warmup()

        # 1. Correctness pass (1 deterministic call per method x age x variant using pool[0])
        for method in methods:
            correctness_results.setdefault(method, {})
            variants = get_method_variants(method)
            for age_key in age_keys:
                if resume and age_key in correctness_results[method]:
                    continue
                sample = fixtures["ages"][age_key]["pool"][0]
                variant_entries: dict[str, Any] = {}
                for variant in variants:
                    res = await _invoke_method(client, method, sample, variant=variant)
                    variant_entries[variant] = _build_correctness_entry(
                        target=target,
                        method=method,
                        age_key=age_key,
                        variant=variant,
                        res=res,
                        output_dir=output_dir,
                        ref_correctness=ref_correctness,
                        reference_dir=reference_dir,
                    )
                correctness_results[method][age_key] = _summarize_correctness_variants(
                    target=target,
                    variant_entries=variant_entries,
                )
                _atomic_write_json(
                    correctness_path,
                    {
                        "schema_version": 2,
                        "target": target,
                        "fixture_sha256": fixture_sha,
                        "results": correctness_results,
                    },
                )

        # 2. Performance pass (rate-limited, rotating across deterministic fixture pool)
        if not correctness_only and samples > 0:
            sem = asyncio.Semaphore(max(1, concurrency))
            for method in methods:
                perf_buckets.setdefault(method, {})
                for age_key in age_keys:
                    if resume and age_key in perf_buckets[method]:
                        continue
                    pool = fixtures["ages"][age_key]["pool"]
                    bucket = await _run_perf_bucket(
                        client=client,
                        sem=sem,
                        method=method,
                        pool=pool,
                        samples=samples,
                    )
                    perf_buckets[method][age_key] = bucket
                    _save_perf_snapshot(
                        perf_path=perf_path,
                        target=target,
                        fixture_sha=fixture_sha,
                        samples=samples,
                        max_rps=max_rps,
                        concurrency=concurrency,
                        buckets=perf_buckets,
                    )

    finished_utc, finished_est = _now_timestamps()
    meta: dict[str, Any] = {
        "schema_version": 1,
        "target": target,
        "label": label or target,
        "fixture_sha256": fixture_sha,
        "methods": list(methods),
        "ages": age_keys,
        "samples_per_bucket": 0 if correctness_only else samples,
        "max_rps": max_rps,
        "concurrency": concurrency,
        "http_version": http_version,
        "correctness_only": correctness_only,
        "started_at_utc": started_utc,
        "started_at_est": started_est,
        "finished_at_utc": finished_utc,
        "finished_at_est": finished_est,
    }
    _atomic_write_json(meta_path, meta)
    return {
        "meta": meta,
        "correctness_path": str(correctness_path),
        "perf_path": str(perf_path) if perf_path.exists() else None,
    }


def _lookup_ref_variant(
    ref_correctness: dict[str, Any],
    method: str,
    age_key: str,
    variant: str,
) -> dict[str, Any] | None:
    age_entry = ref_correctness.get(method, {}).get(age_key)
    if not isinstance(age_entry, dict):
        return None
    variants_map = age_entry.get("variants")
    if isinstance(variants_map, dict):
        return variants_map.get(variant)
    return age_entry


def _summarize_correctness_variants(
    *,
    target: str,
    variant_entries: dict[str, Any],
) -> dict[str, Any]:
    """Aggregate per-variant correctness entries into a bucket summary."""
    total = len(variant_entries)
    if target == "reference":
        statuses = [e.get("status") for e in variant_entries.values()]
        ok_count = sum(1 for s in statuses if s == "ok")
        if ok_count == total:
            agg_status = "ok"
        elif all(s == "reference_unsupported" for s in statuses):
            agg_status = "reference_unsupported"
        elif all(s == "stateful_filter_dropped" for s in statuses):
            agg_status = "stateful_filter_dropped"
        else:
            agg_status = "partial_error"
        summary: dict[str, Any] = {
            "status": agg_status,
            "variants_ok": ok_count,
            "variants_total": total,
            "variants": variant_entries,
        }
        if total == 1:
            only = next(iter(variant_entries.values()))
            for k in ("sha256", "canonical_bytes"):
                if k in only:
                    summary[k] = only[k]
        return summary

    passed_count = sum(1 for e in variant_entries.values() if e.get("match") is True)
    all_match = passed_count == total
    return {
        "match": all_match,
        "status": "exact_match" if all_match else "variant_mismatch",
        "variants_passed": passed_count,
        "variants_total": total,
        "variants": variant_entries,
    }


def _build_correctness_entry(
    *,
    target: str,
    method: str,
    age_key: str,
    variant: str,
    res: RpcCallResult,
    output_dir: Path,
    ref_correctness: dict[str, Any],
    reference_dir: Path,
) -> dict[str, Any]:
    if target == "reference":
        if not res.ok:
            if res.rpc_error_code == -32601:
                return {
                    "status": "reference_unsupported",
                    "rpc_error_code": res.rpc_error_code,
                    "rpc_error_message": res.rpc_error_message,
                }
            if method == "eth_getFilterLogs" and res.rpc_error_code == -32602:
                return {
                    "status": "stateful_filter_dropped",
                    "rpc_error_code": res.rpc_error_code,
                    "rpc_error_message": res.rpc_error_message,
                    "note": "Stateful filter dropped behind load-balanced proxy; candidate will be verified against eth_getLogs oracle.",
                }
            return {
                "status": "error",
                "error_category": res.error_category,
                "rpc_error_code": res.rpc_error_code,
                "rpc_error_message": res.rpc_error_message,
            }

        normalized = normalize_rpc_value(method, res.result)
        digest, byte_len = canonical_sha256(method, res.result)
        entry: dict[str, Any] = {
            "status": "ok",
            "sha256": digest,
            "canonical_bytes": byte_len,
            "response_bytes": res.response_bytes,
            "latency_ms": round(res.latency_ms, 2),
        }
        if byte_len <= INLINE_PAYLOAD_MAX_BYTES:
            entry["canonical_result"] = normalized
        elif byte_len <= MAX_GZIP_PAYLOAD_BYTES:
            suffix = "" if variant == "default" else f"_{variant}"
            rel_path = f"payloads/{method}_{age_key}{suffix}.json.gz"
            save_gzipped_payload(output_dir / rel_path, normalized)
            entry["payload_file"] = rel_path
        else:
            entry["payload_omitted"] = "exceeds_max_gzip_payload_bytes"
        return entry

    # Candidate target
    ref_entry = _lookup_ref_variant(ref_correctness, method, age_key, variant)
    eth_get_logs_ref = _lookup_ref_variant(ref_correctness, "eth_getLogs", age_key, variant)
    comparison = _compare_against_reference(
        method=method,
        age_key=age_key,
        res=res,
        ref_entry=ref_entry,
        ref_dir=reference_dir,
        eth_get_logs_ref=eth_get_logs_ref,
    )
    comparison["latency_ms"] = round(res.latency_ms, 2)
    return comparison


async def _run_perf_bucket(
    *,
    client: RpcClient,
    sem: asyncio.Semaphore,
    method: str,
    pool: list[dict[str, Any]],
    samples: int,
) -> dict[str, Any]:
    variants = get_method_variants(method)
    latencies_ms: list[float] = []
    error_categories: list[str] = []
    lat_by_variant: dict[str, list[float]] = {v: [] for v in variants}
    err_by_variant: dict[str, list[str]] = {v: [] for v in variants}
    hashes_by_query: dict[tuple[int, str], set[str]] = {}
    seen_queries: set[tuple[int, str]] = set()

    # Stratified cold-cache schedule: each variant gets equal samples while jumping randomly across all pool blocks
    rng = random.Random(f"{method}:{len(pool)}:{len(variants)}")
    shuffled_pools: dict[str, list[int]] = {}
    for v in variants:
        idxs = list(range(len(pool)))
        rng.shuffle(idxs)
        shuffled_pools[v] = idxs
    schedule: list[tuple[int, str]] = [
        (shuffled_pools[variants[i % len(variants)]][(i // len(variants)) % len(pool)], variants[i % len(variants)])
        for i in range(samples)
    ]

    async def _one(idx: int) -> None:
        pool_idx, variant = schedule[idx]
        sample = pool[pool_idx]
        query_key = (pool_idx, variant)
        seen_queries.add(query_key)
        async with sem:
            res = await _invoke_method(client, method, sample, variant=variant)
        if res.ok:
            lat = round(res.latency_ms, 2)
            latencies_ms.append(lat)
            lat_by_variant[variant].append(lat)
            digest, _ = canonical_sha256(method, res.result)
            hashes_by_query.setdefault(query_key, set()).add(digest)
        else:
            cat = res.error_category or "unknown_error"
            error_categories.append(cat)
            err_by_variant[variant].append(cat)

    tasks = [asyncio.create_task(_one(i)) for i in range(samples)]
    await asyncio.gather(*tasks)

    stats = summarize_latencies(latencies_ms, error_categories)
    # Detect mid-run non-determinism across repeated calls to the same (block, variant) query
    inconsistent_queries = [
        f"pool[{p_idx}]:{var}"
        for (p_idx, var), digests in sorted(hashes_by_query.items())
        if len(digests) > 1
    ]
    stats["consistent_responses"] = len(inconsistent_queries) == 0
    if inconsistent_queries:
        stats["inconsistent_queries"] = inconsistent_queries
    stats["unique_queries"] = len(seen_queries)
    stats["variants"] = list(variants)
    stats["by_variant"] = {
        v: {
            **summarize_latencies(lat_by_variant[v], err_by_variant[v]),
            "latencies_ms": lat_by_variant[v],
        }
        for v in variants
    }
    stats["latencies_ms"] = latencies_ms
    return stats


def _save_perf_snapshot(
    *,
    perf_path: Path,
    target: str,
    fixture_sha: str,
    samples: int,
    max_rps: float,
    concurrency: int,
    buckets: dict[str, dict[str, Any]],
) -> None:
    by_method: dict[str, Any] = {}
    by_method_variant: dict[str, dict[str, Any]] = {}
    for method, age_map in buckets.items():
        all_lat: list[float] = []
        all_errs: list[str] = []
        var_lat: dict[str, list[float]] = {}
        var_errs: dict[str, list[str]] = {}
        for b in age_map.values():
            all_lat.extend(b.get("latencies_ms", []))
            for cat, count in b.get("error_breakdown", {}).items():
                all_errs.extend([cat] * count)
            for var, vstats in b.get("by_variant", {}).items():
                var_lat.setdefault(var, []).extend(vstats.get("latencies_ms", []))
                var_errs.setdefault(var, [])
                for cat, count in vstats.get("error_breakdown", {}).items():
                    var_errs[var].extend([cat] * count)
        by_method[method] = summarize_latencies(all_lat, all_errs)
        if var_lat:
            by_method_variant[method] = {
                var: summarize_latencies(var_lat[var], var_errs.get(var, []))
                for var in var_lat
            }

    _atomic_write_json(
        perf_path,
        {
            "schema_version": 2,
            "target": target,
            "fixture_sha256": fixture_sha,
            "samples_per_bucket": samples,
            "max_rps": max_rps,
            "concurrency": concurrency,
            "by_method": by_method,
            "by_method_variant": by_method_variant,
            "buckets": buckets,
        },
    )
