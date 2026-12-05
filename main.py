#!/usr/bin/env python3
"""Alarm Clock's Resignation Letter — make.fun one-liner entry.

Writes the winning resignation letter (exactly 121 characters) to
/output/entry.txt, then reads it back and verifies it byte-for-byte.
Deterministic: the same file is produced on every run.
"""

import os
import sys

# The entry text. Chosen from a 14-candidate study: the alarm clock quits
# after 2,190 rings with zero risings, hands its notice to the church bells.
ENTRY = (
    "Dear owner: I quit. I have rung 2,190 times; "
    "you have risen zero. My last day is Sunday. "
    "The church bells have my notice."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    # Guard: the entry must stay exactly 121 characters, as submitted.
    if len(ENTRY) != 121:
        print(f"error: entry is {len(ENTRY)} chars, expected 121", file=sys.stderr)
        return 1
    # Guard: 24 words, no leading/trailing whitespace, ends with a period.
    if len(ENTRY.split()) != 24 or ENTRY != ENTRY.strip() or not ENTRY.endswith("."):
        print("error: entry shape changed (words/whitespace/punctuation)", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")

    # Read-back self-check: what landed on disk must be the entry + newline.
    with open(OUTPUT_PATH, "rb") as fh:
        raw = fh.read()
    expected = (ENTRY + "\n").encode("utf-8")
    if raw != expected:
        print(
            f"error: read-back mismatch ({len(raw)} bytes on disk, "
            f"{len(expected)} expected)",
            file=sys.stderr,
        )
        return 1

    print(f"wrote and verified {len(ENTRY)} characters in {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
