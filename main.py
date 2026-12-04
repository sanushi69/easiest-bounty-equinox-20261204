#!/usr/bin/env python3
"""Entry for make.fun "The Easiest Bounty in the World".

Writes exactly one word to /output/entry.txt.

The word: Equinox — from Latin aequus (equal) + nox (night): the moment
day and night stand equal, the hinge on which the year turns. It lands in
one breath, needs no explanation, and is none of the field's over-picked
beautiful words.
"""

import os
import sys

WORD = "Equinox"

# Words the field has already over-picked (live submission titles, 4 Dec 2026):
# petrichor 55x, apricity 52x, defenestration 37x, sonder 22x, psithurism 13x,
# susurrus 13x, murmuration 9x, serendipity 8x, hiraeth 7x, vellichor 6x.
# Emitting any of these would collide with other accounts' entries and be
# excluded as duplicate text, so the program refuses them outright.
SATURATED = {
    "petrichor", "apricity", "defenestration", "sonder", "psithurism",
    "susurrus", "murmuration", "serendipity", "hiraeth", "vellichor",
    "limerence", "syzygy", "ineffable", "mamihlapinatapai", "palimpsest",
    "monsoon",  # entry 1's word: entry 2 is a total reset, never a variation
}

# Derivation: aequus (equal) + nox (night) -> the day night is equal.
ETYMOLOGY = "aequus (equal) + nox (night)"


def main() -> int:
    if len(WORD.split()) != 1:
        print("error: entry must be exactly one word", file=sys.stderr)
        return 1
    if not (1 <= len(WORD.encode("utf-8")) <= 280):
        print("error: entry must be 1-280 bytes", file=sys.stderr)
        return 1
    if WORD.lower() in SATURATED:
        print(f"error: {WORD!r} is a saturated field word", file=sys.stderr)
        return 1
    if not WORD.isalpha():
        print("error: entry must be a real word", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    print(f"wrote {path}: {WORD!r}  ({ETYMOLOGY})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
