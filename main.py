#!/usr/bin/env python3
"""Entry for u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7.

Writes the final single emoji to /output/entry.txt.
"""
import os

ENTRY = "🫠"

MAX_CHARS = 280  # gate: /output/entry.txt must be 1-280 chars; exactly one emoji


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS, "entry violates the length gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
