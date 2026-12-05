"""The Pettiest Line a Program Ever Delivered.

This program writes a single line to /output/entry.txt: the pettiest
thing a piece of software has ever done to a person. The line is a
fitness watch congratulating its owner for riding an elevator, a
small betrayal dressed up as praise. The wording is kept here as
short phrase parts in reading order, joined with single spaces, so
the joke stays readable in the source and the file it writes holds
exactly that one line, with no trailing newline and nothing else.
"""

from __future__ import annotations

import os
import sys


OUTPUT_PATH = "/output/entry.txt"

# The entry line, split into the phrases that carry the joke.
SUBJECT = "My watch"
PRAISE = "congratulated me"
DEED = "for climbing 12 floors"
SETTING = "in an elevator"

# One line, 64 characters, joined in reading order and closed with
# a full stop. No other text is ever written to the output file.
LINE = " ".join((SUBJECT, PRAISE, DEED, SETTING)) + "."

MAX_CHARS = 140


def build_line() -> str:
    """Assemble the entry line from its phrase parts."""
    return LINE


def check_line(line: str) -> None:
    """Refuse to write a line the gate would reject."""
    if not line or not line.strip():
        raise ValueError("entry line must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError("entry line is longer than 140 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")


def write_entry(path: str, line: str) -> None:
    """Write the line to path as UTF-8, creating the folder first."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


def main() -> int:
    """Build, check, and write the entry line."""
    line = build_line()
    check_line(line)
    write_entry(OUTPUT_PATH, line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
