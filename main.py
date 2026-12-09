#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours.

Writes one line to /output/entry.txt (or argv[1]): a single predicted
lowest SOL price in USD for the next 24 hours, plus a few words on why.
Deterministic, offline, stdlib only. No trailing newline.
"""

import hashlib
import os
import re
import sys

LINE = (
    "SOL bottoms at $55.60 in the next 24 hours - crash momentum breaks "
    "the Dec 6 low of $56.49 as BTC keeps dragging the market down."
)


def check(line: str) -> None:
    if not (1 <= len(line) <= 180):
        raise SystemExit(f"line is {len(line)} chars, gate is 1-180")
    if line != line.strip() or not line.strip():
        raise SystemExit("line must not be blank or have edge whitespace")
    if "\n" in line or "\r" in line or "\t" in line:
        raise SystemExit("line must be a single line")
    prices = re.findall(r"\$\d+(?:\.\d+)?", line)
    if not re.search(r"bottoms at \$\d+\.\d+", line):
        raise SystemExit("line must commit to one exact call price")
    if len(prices) > 2:
        raise SystemExit("line must name at most two prices (call + level)")
    if " or " in line.lower():
        raise SystemExit("line must commit to one exact number, no hedge")
    if "maybe" in line.lower() or "could" in line.lower():
        raise SystemExit("line must take a bold position, no maybes")


def main() -> None:
    check(LINE)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    data = LINE.encode("utf-8")
    with open(out, "wb") as fh:
        fh.write(data)
    with open(out, "rb") as fh:
        back = fh.read()
    if back != data:
        raise SystemExit("read-back mismatch")
    print(hashlib.sha256(back).hexdigest())


if __name__ == "__main__":
    main()
