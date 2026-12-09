#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes a single funny, believable excuse for arriving late to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when unset).
Python standard library only; deterministic output.
"""

import os
import sys

# Draft 2 (revised): the magpie line is cute, but a bird stealing keys
# strains believability at second glance (criterion 3). This one lands
# faster and holds up: a real situation, and the punchline is the polite
# moral logic of not overtaking a hearse.
EXCUSE = "Sorry, I got stuck behind a hearse and it felt wrong to overtake."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
