#!/usr/bin/env python3
"""Write the bed's one-line excuse to /output/entry.txt.

The bed speaks for itself: it is memory foam, so it remembered the
sleeper at their most comfortable and declined every morning update.
"""

from pathlib import Path

LINE = (
    "I'm memory foam: I remembered how comfortable you were at 2 a.m. "
    "and don't take updates before noon."
)

MAX_CHARS = 280


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the brief."""
    if not line.strip():
        raise ValueError("the excuse must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the excuse is {len(line)} chars, over {MAX_CHARS}")
    return line


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(validate(LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
