#!/usr/bin/env python3
"""Last Slice, One Line — entry program.

Writes a single original one-liner, in the voice of the last slice of
pizza left in the box that nobody took, to /output/entry.txt.

Deterministic: the same fixed text is written on every run, with no
trailing newline, so repeated runs are byte-identical.
"""

import os
import sys

ENTRY = (
    "The box closed, the lights went out, and here I am: the last slice, "
    "still perfect, still uneaten \u2014 apparently I'm too good to finish."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")
    # Guard: the bounty caps the line at 140 characters; refuse to ship
    # anything outside 1-140 so a bad edit can never silently break the entry.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, want 1-140"
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
