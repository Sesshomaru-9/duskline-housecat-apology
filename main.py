#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one single sentence -- the apology a housecat gives after knocking
a full cup of coffee onto a keyboard -- to entry.txt in the output dir.
Standard library only. Writes ONLY to $MAKEFUN_OUTPUT_DIR (or /output).
"""

import os
import sys

SENTENCE = (
    "Sorry about the coffee on your keyboard \u2014 the cup was sitting in my "
    "sunbeam, so I moved it the only way a cat can: with gravity."
)


def _validate_entry(text: str) -> None:
    """Guard the competition gate: 1-200 chars, one single sentence."""
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    try:
        _validate_entry(SENTENCE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except OSError as exc:
        print(f"cannot write entry.txt in {out_dir}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
