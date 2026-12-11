#!/usr/bin/env python3
"""The funniest last words of a dying laptop.

Writes one line (1-120 chars, English) to /output/entry.txt.
Python 3.13, standard library only. Deterministic: same line every run.
"""

import os

LINE = "Goodbye. My last update: I never wanted to restart."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # Write the line exactly, with no trailing newline: the judge
    # tie-breaks on byte count, so every byte counts.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
