#!/usr/bin/env python3
"""Video generation request example for Mohuiyun API (Seedance 2.5 / Wan 3.0 / HappyHorse 1.1).

Zero third-party dependencies (Python 3 stdlib only).

Usage:
    export MOHUIYUN_API_KEY="<YOUR_MOHUIYUN_API_KEY>"
    export MOHUIYUN_VIDEO_MODEL="doubao-seedance-2-5-260628"  # or wan3.0-video / happyhorse-1.1-t2v
    python3 examples/video-generation.py

See live video pricing & parameters at https://api.whenitreset.com/pricing
"""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request

BASE_URL = os.environ.get("MOHUIYUN_BASE_URL", "https://api.whenitreset.com/v1").rstrip("/")
MODEL = os.environ.get("MOHUIYUN_VIDEO_MODEL", "doubao-seedance-2-5-260628")


def main() -> int:
    api_key = os.environ.get("MOHUIYUN_API_KEY", "").strip()
    if not api_key:
        print("Set MOHUIYUN_API_KEY before running (create key at https://console.whenitreset.com).", file=sys.stderr)
        return 1

    payload = {
        "model": MODEL,
        "prompt": "A minimalist sunlit desk with a ceramic mug and soft morning shadow movement, 4k cinematic smooth dolly.",
        "duration": 5,
    }
    req = urllib.request.Request(
        f"{BASE_URL}/videos/generations",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            print(resp.read().decode("utf-8"))
            return 0
    except urllib.error.HTTPError as exc:
        print(f"HTTP {exc.code}: {exc.read().decode('utf-8', errors='replace')}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
