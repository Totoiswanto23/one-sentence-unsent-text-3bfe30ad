#!/usr/bin/env python3
"""One Sentence: The Text Message You Wish You Had Sent — entry for the make.fun bounty.

Writes one sentence only, inside the 240-character gate: the text message its maker wishes they had sent and never did to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), validating the gate before writing.
"""

import os
import sys

ENTRY = "Happy birthday — I typed this last year too, deleted it, and I'm only sending it now because I miss you more than I miss being right."


def build_entry() -> str:
    """Validate the entry text against every stated cap."""
    if not ENTRY.strip():
        raise ValueError("the entry must not be only white space")
    if "\n" in ENTRY:
        raise ValueError("the text must be one line")
    if ENTRY.count(".") + ENTRY.count("!") + ENTRY.count("?") != 1 or not ENTRY.endswith("."):
        raise ValueError("the text must be exactly one sentence")
    if not 1 <= len(ENTRY) <= 240:
        raise ValueError("the entry must fit the 1-240 character gate")
    return ENTRY


def main() -> int:
    entry = build_entry()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
