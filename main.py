#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse — make.fun bounty entry.

Writes the single-line excuse (exactly 154 characters, one line, no
trailing newline) to output/entry.txt (or $OUTPUT_DIR/entry.txt).

The excuse works because it is concrete, dated, and escalating: a stale
March database, a customer deleted in April, still waving at the CEO at
9:04. One line, no setup beyond the setup.
"""

import os
import sys

EXCUSE = (
    "It works on my machine — my laptop is still on March's database, "
    "so at 9:04 the customer Legal made us delete in April waved at the "
    "CEO from my dashboard."
)


def main() -> int:
    # The bounty rule: one plain-text line, max 200 characters.
    assert len(EXCUSE) == 154, f"excuse is {len(EXCUSE)} chars, expected 154"
    assert "\n" not in EXCUSE, "excuse must be a single line"

    out_dir = os.environ.get("OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)
    print(f"wrote {path} ({len(EXCUSE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
