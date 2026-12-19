#!/usr/bin/env python3
"""Read-only public smoke check for the deployed SENTINEL-01 PWA."""
import json
import os
import re
import sys
import time
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen

BASE = os.getenv("SITE_URL", "https://titanil0.github.io/sentinel-01/").rstrip("/") + "/"
TIMEOUT = 15
RETRIES = 3
REQUIRED = {
    "index.html": ("text/html", b"SENTINEL-01"),
    "manifest.webmanifest": ("application/manifest+json", b"SENTINEL-01"),
    "sw.js": ("javascript", None),
    "privacy.html": ("text/html", b"Confidentialit"),
    "terms.html": ("text/html", b"Conditions"),
}


def fetch(path):
    last = None
    for attempt in range(RETRIES):
        try:
            req = Request(
                BASE + path,
                headers={
                    "User-Agent": "SENTINEL-01-public-smoke-check/1.1",
                    "Cache-Control": "no-cache",
                },
            )
            with urlopen(req, timeout=TIMEOUT) as response:
                if response.status != 200:
                    raise RuntimeError(f"{path}: HTTP {response.status}")
                return response.read(2_000_000), response.headers.get("Content-Type", "").lower()
        except (URLError, TimeoutError, RuntimeError) as exc:
            last = exc
            if attempt + 1 < RETRIES:
                time.sleep(2**attempt)
    raise RuntimeError(f"{path}: {last}")


def expected_service_worker_cache():
    source_path = Path(__file__).resolve().parents[1] / "sw.js"
    source = source_path.read_text(encoding="utf-8")
    match = re.search(r"const CACHE\s*=\s*['\"]([^'\"]+)['\"]", source)
    if not match:
        raise RuntimeError("local sw.js: cache identifier is missing")
    return match.group(1).encode("utf-8")


def main():
    print(f"Read-only availability check: {BASE}")
    expected_cache = expected_service_worker_cache()
    for path, (expected_type, marker) in REQUIRED.items():
        body, content_type = fetch(path)
        if expected_type not in content_type:
            raise RuntimeError(f"{path}: unexpected Content-Type {content_type!r}")
        if path == "sw.js":
            marker = expected_cache
        if marker is not None and marker not in body:
            raise RuntimeError(f"{path}: expected marker {marker.decode('utf-8', errors='replace')!r} missing")
        print(f"PASS {path}: HTTP 200, {len(body)} bytes, content type OK")
    manifest = json.loads(fetch("manifest.webmanifest")[0])
    if manifest.get("start_url") != "./" or manifest.get("display") != "standalone":
        raise RuntimeError("Unexpected PWA launch configuration")
    print("PASS manifest JSON and PWA launch configuration")
    print(f"PASS deployed service-worker cache matches repository ({expected_cache.decode()})")
    print("LIMIT: public HTTP checks only; not user monitoring, a security audit, or an uptime SLA.")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
