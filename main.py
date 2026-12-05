#!/usr/bin/env python3
"""Indonesia in One Line — entry program.

Writes one line (171 characters) promoting Indonesia to the world
to $MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only; no network
access; writes only to MAKEFUN_OUTPUT_DIR.
"""

import os
import sys

ENTRY = "At dawn on Mount Bromo, fog pours off the crater like a slow river and the sky catches fire — and the flight that brought you here cost less than the phone in your pocket."


def validate_entry(text: str) -> None:
    """Fail loudly if the line breaks the bounty gate (UTF-8 text of
    1-280 characters, not only whitespace, single line) instead of
    submitting a bad entry."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} characters, must be 1-280")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> int:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
