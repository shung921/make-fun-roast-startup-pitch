#!/usr/bin/env python3
"""One-Liner Roast: Tech Startup Pitches.

Writes one roast line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Deterministic: the same line, byte for byte, every run.
"""

import os

LINE = "We're pre-revenue, pre-product and pre-launch, but our valuation is post-common-sense."

# Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters, not
# only white space. The line is written with no trailing newline: on an
# exact tie the smaller text (fewer bytes) places first, so every byte
# counts. Fail loudly here rather than shipping an invalid entry.
assert 1 <= len(LINE) <= 160 and LINE.strip(), "entry line fails the gate"

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
