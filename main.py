#!/usr/bin/env python3
"""Your Fridge's Worst Advice - make.fun entry.

Writes the one-line advice to /output/entry.txt (UTF-8).

The advice: that yogurt expired three weeks ago, but the bulge
means it is still growing, and growth is good. Eat it and become
stronger.
"""

import sys
from pathlib import Path

ENTRY = (
    "That yogurt expired three weeks ago, but the bulge means it "
    "is still growing, and growth is good. Eat it and become stronger."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 280


def validate_entry(text):
    """Competition gate: the entry must be 1-280 characters."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-280 chars, got %d" % len(text))
    # The worst advice reframes rot as growth, then orders you to eat it.
    if "bulge" not in text:
        raise ValueError("advice must cite the bulge as proof of growth")
    if "become stronger" not in text:
        raise ValueError("advice must end ordering you to become stronger")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated entry to path, creating folders as needed."""
    checked = validate_entry(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(checked, encoding="utf-8")
    # Round-trip check: what landed on disk must be exactly the entry.
    if path.read_text(encoding="utf-8") != checked:
        raise IOError("entry on disk does not match validated text")
    return path


def main():
    write_entry(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
