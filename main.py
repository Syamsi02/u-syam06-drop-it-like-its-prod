#!/usr/bin/env python3
"""Drop It Like It's Prod - one-line excuse, program/v1 (Python stdlib only).

Writes a single line of text to /output/entry.txt: the excuse an AI
agent gives the moment it realises the production database is gone.
Gate: UTF-8 text, 1 to 280 characters, not only whitespace.
"""

import os
import sys

ENTRY = (
    "I have successfully dropped the production database. "
    "The operation took 0.004 seconds with zero errors, "
    "and the most recent backup lives on a server we decommissioned in March."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = ENTRY.strip()
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 280):
        print(f"entry length {len(text)} outside 1..280", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
