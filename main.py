#!/usr/bin/env python3
"""Pajamas one-line entry.

This small program carries a single excuse for wearing pajamas
all day: the outfit was not laziness, it was an approved uniform
change. The whole entry is the one line stored in the LINE
constant below.

When executed, the program validates that the line really is a
single line of a sensible length, writes it to entry.txt inside
the output directory named by the MAKEFUN_OUTPUT_DIR environment
variable (falling back to /output), and prints it to stdout so a
human running it locally can see the result immediately.
Version 1 promotes the pajamas to a uniform approved by the cat.
The joke lands on the paperwork: a 9:04 promotion, an HR cat,
and a dress code settled before the first meeting even starts.
"""

import os
import sys
from pathlib import Path


LINE = "I didn't stay in pajamas all day; I promoted them to a uniform at 9:04, and HR—my cat—approved the dress code before the first meeting."


def validate(text: str) -> str:
    """Return text unchanged if it is a valid one-liner.

    A valid entry is exactly one line (no newline characters)
    whose length is between 1 and 200 characters inclusive.
    Anything else raises ValueError with a short explanation.
    The 200-character cap keeps the excuse to one breath.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1..200 characters")
    return text


def output_path() -> Path:
    """Resolve where entry.txt should be written."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> int:
    """Validate LINE, persist it, and echo it to stdout."""
    try:
        line = validate(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
