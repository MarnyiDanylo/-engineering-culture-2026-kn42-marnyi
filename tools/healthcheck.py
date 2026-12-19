#!/usr/bin/env python3
"""Перевірка доступності сервісу через GET /health із таймаутом."""

import json
import sys
import urllib.error
import urllib.request


def main() -> int:
    if len(sys.argv) < 2:
        print("Використання: python3 tools/healthcheck.py <base_url>", file=sys.stderr)
        return 2

    base_url = sys.argv[1].rstrip("/")
    try:
        with urllib.request.urlopen(f"{base_url}/health", timeout=5) as response:
            if response.status != 200:
                return 1
            payload = json.loads(response.read().decode("utf-8"))
            return 0 if payload.get("status") == "ok" else 1
    except (urllib.error.URLError, TimeoutError, ValueError, OSError):
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
