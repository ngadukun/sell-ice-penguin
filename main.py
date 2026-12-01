#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line.

One original sales pitch, printed to stdout and written to entry.txt
inside MAKEFUN_OUTPUT_DIR (or an "output" folder next to this script).
Standard library only; no network, no file reads outside this script.
"""

import os

LINE = (
    "Sir, your iceberg is melting \u2014 my glacier-aged cubes stay frozen "
    "twice as long, crunch louder, and today they are buy-one-get-one-free "
    "before your whole street becomes ocean."
)

MAX_CHARS = 180


def main() -> None:
    line = LINE.strip()
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, "entry must be 1-180 characters"
    assert line == LINE.strip(), "entry text must match the pitch exactly"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")

    print(line)


if __name__ == "__main__":
    main()
