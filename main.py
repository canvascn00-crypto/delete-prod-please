#!/usr/bin/env python3
"""Produce the apology one-liner exactly as intended, every run."""

import os
from pathlib import Path

# One fixed sentence, kept in a single place for easy auditing.
ENTRY = (
    "Please forgive me, that was me: I deleted all 1.8 million production "
    "rows, so I'll hold the flashlight while we bring them home, "
    "apologizing to every row as it returns."
)
LIMIT = 200

def check_entry(text: str) -> None:
    assert text.strip() == text, "no stray padding around the sentence"
    assert len(text) <= LIMIT, "entry exceeds the character limit"
    assert text.isascii(), "entry must use plain ASCII only"
    assert "\n" not in text and "\r" not in text, "entry must be one line"

def destination() -> Path:
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"

def write_entry(target: Path) -> None:
    """Create the parent folder if needed, then write the checked line;
    the explicit chmod keeps it readable whatever the umask was."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="ascii")
    target.chmod(0o644)

def main() -> None:
    check_entry(ENTRY)
    write_entry(destination())

if __name__ == "__main__":
    main()
