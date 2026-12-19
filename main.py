#!/usr/bin/env python3
"""Write the make.fun text entry for the cat-out-of-office competition."""
import os

ENTRY_TEXT = (
    "Out of office: my human's on vacation and I'm in charge \u2014 urgent emails "
    "will be sat on, knocked off the counter, and reviewed after my nap; tuna may expedite."
)

DEFAULT_OUTPUT_DIR = "/output"


def write_entry(out_dir=DEFAULT_OUTPUT_DIR):
    """Write ENTRY_TEXT as UTF-8 entry.txt inside out_dir, returning its path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    return write_entry(out_dir)


if __name__ == "__main__":
    print(main())
