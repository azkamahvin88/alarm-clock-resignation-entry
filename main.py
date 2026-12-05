#!/usr/bin/env python3
"""Alarm clock's resignation letter, in one line.

Writes the entry text to <output>/entry.txt for make.fun's
"Your Alarm Clock's Resignation Letter, In One Line" bounty.
Deterministic, no network, no model calls.
"""

import os
import sys

LINE = (
    "Dear owner: I quit. I have rung 2,190 times; you have risen zero. "
    "My last day is Sunday. The church bells have my notice."
)

MIN_CHARS = 1
MAX_CHARS = 199


def main() -> int:
    text = LINE.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        print(
            f"entry is {len(text)} characters, must be {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Read-back self-check: the file on disk must be exactly what we wrote.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text + "\n":
        print("read-back mismatch: entry.txt does not match LINE", file=sys.stderr)
        return 1
    print(f"wrote and verified {len(text)} characters in {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
