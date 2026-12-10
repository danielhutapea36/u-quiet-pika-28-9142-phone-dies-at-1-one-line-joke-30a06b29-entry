#!/usr/bin/env python3
"""Write one funny line about a phone dying at 1% battery to /output/entry.txt."""

import os

LINE = "At 1%, my phone eyed the charger across the room the way I eye the gym: with love, from a distance."

# The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 140
# characters, not only whitespace, on a single line.
OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main():
    line = LINE.strip()
    if not (1 <= len(line) <= 140):
        raise ValueError(f"line is {len(line)} characters, gate needs 1-140")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
