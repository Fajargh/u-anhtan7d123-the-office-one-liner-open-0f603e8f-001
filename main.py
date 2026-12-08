#!/usr/bin/env python3
"""The Office One-Liner Open — writes one office joke to /output/entry.txt.

Run: python3 main.py
"""

import os

JOKE = (
    "The deadline moved three times this week, so I started a betting pool "
    "on when it moves next. I'm winning, which makes it the most productive "
    "thing I've done all quarter."
)


def main() -> None:
    # Gate: the entry must be 1-280 UTF-8 characters, not only whitespace.
    if not (1 <= len(JOKE) <= 280) or not JOKE.strip():
        raise ValueError(f"joke is {len(JOKE)} chars; must be 1-280")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(f"wrote /output/entry.txt ({len(JOKE)} chars)")


if __name__ == "__main__":
    main()
