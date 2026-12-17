#!/usr/bin/env python3
"""Funniest realistic 2030 prediction, at most 160 characters.

Candidates considered:
1. A fridge ordering milk while I forget why I entered the room --
   relatable, but smart-home jokes are crowded.
2. Dad asking the house to lower the heat and the house checking
   with him like Mom -- warm, though slower to land.
3. AI assistants opening a meeting by apologizing for booking it --
   plausible office life in 2030, specific, and the twist is that
   the automation creates the very meeting nobody needed.
Option 3 wins on wit plus believability, and it is a clean break
from the previous grandma-in-a-self-driving-car entry.
"""
import os
import sys

LINE = (
    "In 2030, every 9 a.m. meeting will open with our AI assistants "
    "apologizing to each other for booking a meeting nobody needed."
)
MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE and LINE == LINE.strip()
    out = sys.argv[1] if len(sys.argv) > 1 else (
        "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    )
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
