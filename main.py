#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade — make.fun entry.

Writes a single-sentence entry (1-180 characters) to /output/entry.txt.
Pure stdlib only. No local copy of entry.txt is written next to the script.
"""

import os

ENTRY = (
    "I fry six garlic cloves in two spoons of oil until golden, spoon "
    "chilli crisp over noodles simmered three minutes, and the 40-cent "
    "packet tastes like a night-market stall."
)


def main():
    entry = ENTRY.strip()
    if not 1 <= len(entry) <= 180:
        raise ValueError(f"entry length {len(entry)} out of 1-180 range")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
