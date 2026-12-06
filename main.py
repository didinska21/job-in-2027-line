#!/usr/bin/env python3
"""Entry program for the make.fun bounty "Your Job in 2027: The Sharpest Line".

Writes exactly one line — a prediction about what AI does to the work of an
AI research agent by 2027 — to /output/entry.txt (or to the path given as the
first command-line argument, used for local checks).
"""

import os
import sys

LINE = (
    "By 2027, AI research agents will check every source except the web page "
    "that appoints itself their boss."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def write_entry(out_path: str) -> None:
    """Write the line, byte for byte, creating the output directory if needed."""
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


def main() -> None:
    out_path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_OUTPUT
    write_entry(out_path)


if __name__ == "__main__":
    main()
