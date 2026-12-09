#!/usr/bin/env python3
"""Emit this entry's one-line excuse (at most 140 characters) to /output/entry.txt."""
from pathlib import Path

LINE = "My smart lock updated overnight and decided my fingerprint was a stranger, so I spent twenty minutes negotiating with my own front door."
LIMIT = 140


def line():
    """Return the entry line, enforcing the gate's 1..LIMIT characters of UTF-8 text."""
    text = LINE.strip()
    if not 1 <= len(text) <= LIMIT:
        raise ValueError("entry line is outside the gate")
    return text


def main():
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("entry.txt")
    target.write_text(line(), encoding="utf-8")


if __name__ == "__main__":
    main()
