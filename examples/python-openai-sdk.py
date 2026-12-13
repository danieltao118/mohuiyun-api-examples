#!/usr/bin/env python3
"""Minimal Python example for Mohuiyun API (https://api.whenitreset.com/v1).

Usage:
    pip install openai
    export MOHUIYUN_API_KEY="<YOUR_MOHUIYUN_API_KEY>"
    python3 examples/python-openai-sdk.py
"""

from __future__ import annotations

import os
import sys

from openai import OpenAI

BASE_URL = os.environ.get("MOHUIYUN_BASE_URL", "https://api.whenitreset.com/v1")
MODEL = os.environ.get("MOHUIYUN_MODEL", "deepseek-v4.1-flash-261017")


def main() -> int:
    api_key = os.environ.get("MOHUIYUN_API_KEY", "").strip()
    if not api_key:
        print("Set MOHUIYUN_API_KEY before running (create key at https://console.whenitreset.com).", file=sys.stderr)
        return 1

    client = OpenAI(api_key=api_key, base_url=BASE_URL)
    stream = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a concise engineering assistant."},
            {"role": "user", "content": "Give 3 bullet points on why OpenAI-compatible gateways simplify multi-model routing."},
        ],
        max_tokens=256,
        stream=True,
    )
    for chunk in stream:
        delta = chunk.choices[0].delta.content if chunk.choices else None
        if delta:
            print(delta, end="", flush=True)
    print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
