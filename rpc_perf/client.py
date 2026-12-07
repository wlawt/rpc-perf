"""Pooled, rate-limited JSON-RPC client with strict URL redaction."""

from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Any

import httpx

from rpc_perf.config import (
    DEFAULT_HEAVY_TIMEOUT_S,
    DEFAULT_TIMEOUT_S,
    HEAVY_METHODS,
    scrub_sensitive_text,
)
from rpc_perf.stats import AsyncRateLimiter


@dataclass(frozen=True)
class RpcCallResult:
    """Result of a single JSON-RPC call, safe to serialize (never contains URLs)."""

    ok: bool
    latency_ms: float
    result: Any = None
    rpc_error_code: int | None = None
    rpc_error_message: str | None = None
    error_category: str | None = None
    http_status: int | None = None
    response_bytes: int = 0
    http_version: str | None = None


class RpcClient:
    """Async JSON-RPC client with connection pooling and strict max-RPS pacing."""

    def __init__(
        self,
        url: str,
        max_rps: float = 5.0,
        timeout_s: float = DEFAULT_TIMEOUT_S,
        heavy_timeout_s: float = DEFAULT_HEAVY_TIMEOUT_S,
        max_connections: int = 20,
    ) -> None:
        self._url = url
        self._limiter = AsyncRateLimiter(max_rps)
        self._timeout_s = timeout_s
        self._heavy_timeout_s = heavy_timeout_s
        self._req_id = 0
        self._client = httpx.AsyncClient(
            limits=httpx.Limits(
                max_connections=max_connections,
                max_keepalive_connections=max_connections,
            ),
            headers={"Content-Type": "application/json"},
            follow_redirects=False,
        )

    async def __aenter__(self) -> RpcClient:
        return self

    async def __aexit__(self, *_: Any) -> None:
        await self.aclose()

    async def aclose(self) -> None:
        """Close underlying HTTP connections."""
        await self._client.aclose()

    def _next_id(self) -> int:
        self._req_id += 1
        return self._req_id

    async def warmup(self) -> str | None:
        """Pre-warm TLS and connection pool with a single eth_blockNumber call."""
        res = await self.call("eth_blockNumber", [])
        return res.http_version

    async def call(self, method: str, params: list[Any]) -> RpcCallResult:
        """Execute one rate-limited JSON-RPC call.

        Timer starts AFTER acquiring the rate-limit permit and stops AFTER
        reading the full response body. Raw URLs are never included in errors.
        """
        await self._limiter.acquire()
        timeout = self._heavy_timeout_s if method in HEAVY_METHODS else self._timeout_s
        payload = {
            "jsonrpc": "2.0",
            "id": self._next_id(),
            "method": method,
            "params": params,
        }
        t0 = time.perf_counter()
        try:
            resp = await self._client.post(self._url, json=payload, timeout=timeout)
            raw_bytes = await resp.aread()
            latency_ms = (time.perf_counter() - t0) * 1000.0
        except httpx.TimeoutException:
            latency_ms = (time.perf_counter() - t0) * 1000.0
            return RpcCallResult(
                ok=False,
                latency_ms=latency_ms,
                error_category="timeout",
            )
        except httpx.HTTPError as exc:
            latency_ms = (time.perf_counter() - t0) * 1000.0
            return RpcCallResult(
                ok=False,
                latency_ms=latency_ms,
                error_category=f"transport:{type(exc).__name__}",
            )

        if resp.status_code != 200:
            return RpcCallResult(
                ok=False,
                latency_ms=latency_ms,
                error_category=f"http:{resp.status_code}",
                http_status=resp.status_code,
                response_bytes=len(raw_bytes),
                http_version=resp.http_version,
            )

        try:
            data = resp.json()
        except ValueError:
            return RpcCallResult(
                ok=False,
                latency_ms=latency_ms,
                error_category="invalid_json",
                http_status=resp.status_code,
                response_bytes=len(raw_bytes),
                http_version=resp.http_version,
            )

        if not isinstance(data, dict):
            return RpcCallResult(
                ok=False,
                latency_ms=latency_ms,
                error_category="invalid_rpc_envelope",
                http_status=resp.status_code,
                response_bytes=len(raw_bytes),
                http_version=resp.http_version,
            )

        if "error" in data and data["error"] is not None:
            err = data["error"]
            code = err.get("code") if isinstance(err, dict) else None
            msg = str(err.get("message", "")) if isinstance(err, dict) else str(err)
            msg = scrub_sensitive_text(msg, forbidden=(self._url,))
            return RpcCallResult(
                ok=False,
                latency_ms=latency_ms,
                rpc_error_code=code,
                rpc_error_message=msg[:300],
                error_category=f"rpc:{code}",
                http_status=resp.status_code,
                response_bytes=len(raw_bytes),
                http_version=resp.http_version,
            )

        return RpcCallResult(
            ok=True,
            latency_ms=latency_ms,
            result=data.get("result"),
            http_status=resp.status_code,
            response_bytes=len(raw_bytes),
            http_version=resp.http_version,
        )

    async def call_filter_logs(self, filter_params: dict[str, Any]) -> RpcCallResult:
        """Execute eth_newFilter -> timed eth_getFilterLogs -> eth_uninstallFilter.

        All three RPCs are charged against the rate limiter. Only the
        eth_getFilterLogs call is timed and returned.
        """
        setup = await self.call("eth_newFilter", [filter_params])
        if not setup.ok or not isinstance(setup.result, str):
            return RpcCallResult(
                ok=False,
                latency_ms=setup.latency_ms,
                rpc_error_code=setup.rpc_error_code,
                rpc_error_message=setup.rpc_error_message,
                error_category=f"filter_setup:{setup.error_category or 'bad_id'}",
                http_status=setup.http_status,
                http_version=setup.http_version,
            )

        filter_id = setup.result
        try:
            return await self.call("eth_getFilterLogs", [filter_id])
        finally:
            # Best-effort cleanup so stateful filters do not leak on the node
            await self.call("eth_uninstallFilter", [filter_id])
