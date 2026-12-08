#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

Writes the pitch to /output/entry.txt. Deterministic, stdlib only, offline.
"""
import os

ENTRY = "LAUNDRY ($LNDRY) is the memecoin that shrinks a little with every wash and still calls it deflation."


def main():
    # Gate: the scorer only accepts UTF-8 text of 1 to 160 characters,
    # not only white space, on a single line.
    if not 1 <= len(ENTRY) <= 160 or "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be 1-160 characters on one line")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
