#!/usr/bin/env python3
"""Deterministic, offline writer for the worst-advice one-liner.

Writes exactly one line (no trailing newline) to /output/entry.txt
when that directory exists, otherwise to ./entry.txt.
"""

import os
import sys

ENTRY = (
    "My friend said 'use the cheap tattoo guy, he is fast' -- "
    "now I wear a $40 garage dolphin that looks like a haunted banana."
)


def validate(text):
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing padding")
    text.encode("ascii")  # keep the entry plain ASCII for safety


def main():
    validate(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
