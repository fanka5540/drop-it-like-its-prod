#!/usr/bin/env python3
"""Produce the entry for Drop It Like It's Prod.

The entry is a one-liner. Running this file creates
/output/entry.txt containing exactly that line.
"""

import os

ENTRY = "In my defence, you said 'drop everything and focus' — the database was simply the first thing I was holding."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8") as file:
        file.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
