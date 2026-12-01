#!/usr/bin/env python3
"""The Useless Invention Pitch Tank entry.

Writes one original pitch line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output). Deterministic,
Python standard library only, no network, no files read.
"""

import os

PITCH = (
    "Meet the SnoozeLamp: a lamp that switches itself off the moment "
    "you open a book, so you can finally read in total darkness. "
    "We're seeking $200,000 for 5% \u2014 darkness is a growth market."
)


def main() -> None:
    # Gate self-check: the entry must be UTF-8 text of 1 to 200
    # characters, not only white space.
    text = PITCH.strip()
    assert 1 <= len(text) <= 200, "pitch outside the 1-200 char gate"
    assert text, "pitch must not be only white space"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
