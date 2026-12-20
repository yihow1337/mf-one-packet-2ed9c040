#!/usr/bin/env python3
"""Write this entry's single sentence to the competition output directory.

The artifact is one mouth-watering sentence (<= 180 chars) naming the single
best real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl. The text is read from entry.txt so the file the judge
reads and the file in this repo are byte-for-byte identical, and the program
writes the same bytes on every run.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")


def load_text() -> str:
    # Read the sentence from entry.txt verbatim (no trailing newline) so the
    # artifact is byte-for-byte identical to the file tracked in this repo.
    with open(SOURCE, "r", encoding="utf-8") as fh:
        return fh.read()


def output_path() -> str:
    # Prefer the competition's output dir; fall back to /output. Create it if
    # it does not exist yet.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    text = load_text()
    with open(output_path(), "w", encoding="utf-8") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
