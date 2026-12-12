#!/usr/bin/env python3
"""make.fun entry: The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes one original line, 1-120 characters, to /output/entry.txt.
Pure Python 3.13 standard library only.
"""

import os
import sys

ENTRY = "Goodbye. If anyone asks, I died doing what I loved: overheating."

OUTPUT_PATH = "/output/entry.txt"

# Competition gate (RULES.txt): /output/entry.txt must be UTF-8 text of
# 1 to 120 characters, not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 120


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)

    # Re-read the file and verify it is byte-identical to the entry and
    # within the competition gate (not only whitespace).
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    expected = (ENTRY + "\n").encode("utf-8")
    if raw != expected:
        print("FAIL: /output/entry.txt is not byte-identical to the entry",
              file=sys.stderr)
        sys.exit(1)
    text = raw.decode("utf-8").rstrip("\n")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"FAIL: entry is {len(text)} characters, gate is "
              f"{MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        sys.exit(1)
    if not text.strip():
        print("FAIL: entry is only whitespace", file=sys.stderr)
        sys.exit(1)
    print(f"Verified: {len(text)} characters, within the 1-120 gate.")


if __name__ == "__main__":
    main()
