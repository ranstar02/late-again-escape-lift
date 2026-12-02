#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — make.fun entry.

Writes one line, the funniest excuse for being late to work, to
/output/entry.txt. The sealed scorer gates on 1 to 159 characters of
UTF-8 text, so the entry is validated before it is written.

The line: a lift that turned into an escape room overnight. It reads as
a real excuse a person would give a boss, lands its laugh in the words
themselves, keeps a straight face, and uses a premise the rest of the
field will not be using — no alarm, no traffic, no dog.

Stdlib only. Deterministic: no randomness, no network, no input files,
no secrets. Everything this program runs is in this repository.
"""

import os
import sys

# The entry: one line, 107 characters, 109 UTF-8 bytes.
ENTRY = "Sorry I'm late \u2014 my building's lift turned into an escape room overnight and I only just solved my way out."

# The sealed gate: /output/entry.txt must hold 1 to 159 characters of
# UTF-8 text, not only white space. Validate before writing.
MIN_CHARS = 1
MAX_CHARS = 159


def main() -> int:
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"entry is {len(text)} characters, outside {MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    encoded = text.encode("utf-8")
    if len(encoded) > MAX_CHARS:
        print(f"entry is {len(encoded)} UTF-8 bytes, over {MAX_CHARS}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars, {len(encoded)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
