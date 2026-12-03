#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's one-line honest review of its human to /output/entry.txt.
The line is at most 120 characters, as the gate requires.
"""

import os

REVIEW = (
    "Warm laptop, room service, excellent lap \u2014 five stars. "
    "Docked one: he locks the door to a room I don't even want."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 120, f"review is {len(REVIEW)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
