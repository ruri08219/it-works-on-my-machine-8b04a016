#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse — entry program.

Writes the chosen one-line excuse to /output/entry.txt.
The line is a single line of at most 200 characters: the excuse that
comes right after "it works on my machine" when it very clearly does
not work anywhere else.
"""

import os

LINE = (
    "It works on my machine: the laptop where the cache was warm, "
    "the env var was set, and the CEO watched the client click it "
    "exactly once at 3 a.m."
)


def main():
    # Gate guard: the entry must stay one line within the 200-char limit.
    assert "\n" not in LINE and len(LINE) <= 200, "entry must be a single line within the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
