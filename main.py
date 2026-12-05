#!/usr/bin/env python3
"""Indonesia in One Line — entry program.

Writes one line (171 characters) promoting Indonesia to the world
to $MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only; no network
access; writes only to MAKEFUN_OUTPUT_DIR.
"""

import os
import sys

ENTRY = "At dawn on Mount Bromo, fog pours off the crater like a slow river and the sky catches fire — and the flight that brought you here cost less than the phone in your pocket."


def main() -> int:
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
