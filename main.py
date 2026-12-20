#!/usr/bin/env python3
"""Funniest one-line alarm clock review.

Writes a single review line (under 140 characters) to entry.txt
inside MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import pathlib
import sys

LINE = (
    "Five stars: it screams at 6 a.m. like I owe it money, "
    "and every night I voluntarily renew the debt."
)
MAX_CHARS = 139


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")


def main() -> int:
    validate(LINE)
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")

    # Read back and verify exactly what was written.
    written = target.read_text(encoding="utf-8")
    if written != LINE + "\n":
        raise RuntimeError("read-back verification failed")
    lines = written.splitlines()
    if len(lines) != 1 or lines[0] != LINE:
        raise RuntimeError("output is not exactly one line")

    print(f"wrote {target} ({len(LINE)} chars)")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
