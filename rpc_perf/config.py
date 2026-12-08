"""Configuration, constants, .env loading, and URL redaction."""

from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Iterable

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_ENV_PATH = REPO_ROOT / ".env"
DEFAULT_FIXTURES_PATH = REPO_ROOT / "fixtures" / "base_mainnet.json"
DEFAULT_REFERENCE_DIR = REPO_ROOT / "baselines" / "reference"
DEFAULT_RUNS_DIR = REPO_ROOT / "runs"
DEFAULT_SCRIPTS_DIR = REPO_ROOT / "scripts"

AGES_DAYS: tuple[int, ...] = (30, 90, 180, 400)
BASE_BLOCK_TIME_SECONDS = 2

# Canonical Base mainnet USDC proxy (deployed Sept 2023, active across all 30d-400d windows)
BASE_USDC_ADDRESS = "0x833589fcd6edb6e08f4c7c32d4f71b54bda02913"
# ERC20 totalSupply() selector
ERC20_TOTAL_SUPPLY_DATA = "0x18160ddd"
# FiatTokenProxy (ZeppelinOS) implementation storage slot (always non-zero on Base USDC)
USDC_IMPL_SLOT = "0x7050c9e0f4ca769c69bd3a8ef740bc37934f8e2c036e5a723fd8ee048ed3f8c3"
# Canonical Multicall3 on Base mainnet (deployed at genesis / early 2023)
BASE_MULTICALL3_ADDRESS = "0xcA11bde05977b3631167028862bE2a173976CA11"
BASE_WETH_ADDRESS = "0x4200000000000000000000000000000000000006"
BASE_UNISWAP_V3_QUOTER_V2 = "0x3d4e44Eb1374240CE5F1B871ab261CD16335B76a"
UNISWAP_V3_QUOTE_EXACT_INPUT_SINGLE_SELECTOR = "0xc6a5026a"
MULTICALL3_GET_ETH_BALANCE_SELECTOR = "0x4d2301cc"
MULTICALL3_GET_BLOCK_NUMBER_DATA = "0x42cbb15c"
XEN_GLOBAL_RANK_DATA = "0xc5226d35"
# Standard ERC-20 event topics & call selectors
ERC20_TRANSFER_TOPIC = "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"
ERC20_APPROVAL_TOPIC = "0x8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925"
ERC20_DECIMALS_DATA = "0x313ce567"
ERC20_SYMBOL_DATA = "0x95d89b41"
ERC20_BALANCE_OF_SELECTOR = "0x70a08231"
MULTICALL3_AGGREGATE3_SELECTOR = "0x82ad56cb"
DEFAULT_POOL_SIZE = 100
DEFAULT_POOL_STRIDE = 17
# Base mainnet XEN Crypto (cbXEN) and XENFT contracts for heavy-block discovery
BASE_XEN_ADDRESSES: tuple[str, ...] = (
    "0xffcbf84650ce02dafe96926b37a0ac5e34932fa5",
    "0x379002701bf6f2862e3dfdd1f96d3c5e1bf450b6",
)
DEFAULT_XEN_RATIO = 0.5
DEFAULT_XEN_SCAN_RADIUS = 50000

ALL_METHODS: tuple[str, ...] = (
    "eth_feeHistory",
    "eth_getBlockByHash",
    "eth_getBlockByNumber",
    "eth_getBlockReceipts",
    "eth_getBlockTransactionCountByHash",
    "eth_getBlockTransactionCountByNumber",
    "eth_getBalance",
    "eth_getStorageAt",
    "eth_getTransactionCount",
    "eth_getCode",
    "eth_call",
    "eth_simulateV1",
    "eth_getTransactionByHash",
    "eth_getTransactionByBlockHashAndIndex",
    "eth_getTransactionByBlockNumberAndIndex",
    "eth_getTransactionReceipt",
    "eth_getLogs",
    "eth_getFilterLogs",
    "debug_traceTransaction",
    "debug_traceBlockByNumber",
    "trace_block",
)

HEAVY_METHODS: frozenset[str] = frozenset(
    {
        "eth_getBlockReceipts",
        "eth_getLogs",
        "eth_getFilterLogs",
        "debug_traceTransaction",
        "debug_traceBlockByNumber",
        "trace_block",
    }
)

DEFAULT_SAMPLES = 1000
DEFAULT_MAX_RPS = 5.0
DEFAULT_CONCURRENCY = 5
DEFAULT_TIMEOUT_S = 30.0
DEFAULT_HEAVY_TIMEOUT_S = 60.0

# Inline payloads <= 32 KiB in correctness.json; larger payloads are gzipped in payloads/
INLINE_PAYLOAD_MAX_BYTES = 32 * 1024
# Cap gzipped golden payloads at 4 MiB raw JSON to keep git lean; larger payloads compare by SHA-256
MAX_GZIP_PAYLOAD_BYTES = 4 * 1024 * 1024

_URL_RE = re.compile(r"https?://[^\s'\"<>]+", re.IGNORECASE)


def load_dotenv(env_path: Path = DEFAULT_ENV_PATH) -> dict[str, str]:
    """Parse a .env file into a dict without mutating os.environ."""
    values: dict[str, str] = {}
    if not env_path.exists():
        return values
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        key = key.strip()
        val = val.strip().strip('"').strip("'")
        if key:
            values[key] = val
    return values


def resolve_rpc_url(target: str, env_path: Path = DEFAULT_ENV_PATH) -> str:
    """Resolve the RPC URL for 'reference' or 'candidate' from environment or .env."""
    key = target.upper()
    if key not in ("REFERENCE", "CANDIDATE"):
        raise ValueError(f"Unsupported target '{target}'. Expected 'reference' or 'candidate'.")
    url = os.environ.get(key)
    if not url:
        dotenv = load_dotenv(env_path)
        url = dotenv.get(key)
    if not url:
        raise RuntimeError(
            f"Missing {key} environment variable. Copy .env.sample to .env and set {key}."
        )
    return url


def scrub_sensitive_text(text: str, forbidden: Iterable[str] = ()) -> str:
    """Remove any URLs or forbidden secret strings from text before persisting."""
    cleaned = text
    for secret in forbidden:
        if secret:
            cleaned = cleaned.replace(secret, "<REDACTED_URL>")
    cleaned = _URL_RE.sub("<REDACTED_URL>", cleaned)
    return cleaned
