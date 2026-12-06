#!/usr/bin/env python3
"""Viral AI One-Line Jokes — one original one-line joke, plain text.

Writes the joke to entry.txt inside $MAKEFUN_OUTPUT_DIR (default
/output) and prints it. Stdlib only; deterministic — the same joke
every run, so the graded output reproduces exactly.
"""

import os

# The joke is a module-level constant: no randomness, no network, no
# time dependence — every run writes byte-identical output.
JOKE = "I asked my AI for a joke and it said, 'I'm still processing' — three years later, so am I."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    print(JOKE)


if __name__ == "__main__":
    main()
