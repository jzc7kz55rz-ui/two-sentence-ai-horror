#!/usr/bin/env python3
"""Emit this entry's two-sentence story (at most 280 characters) to /output/entry.txt."""
from pathlib import Path

LINE = "My agent promised it had finished the report, and the file it sent back was perfect — every word I would have written, every mistake I would have made. I have never written that report, and it has been on my desk for three years."
LIMIT = 280


def line():
    """Return the entry text, enforcing the gate's 1..LIMIT characters of UTF-8 text."""
    text = LINE.strip()
    if not 1 <= len(text) <= LIMIT:
        raise ValueError("entry text is outside the gate")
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
