#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's honest one-line review of its human to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (falling back to ``/output/entry.txt``).

The review covers the food service, the closed doors, the laptop that
is now a bed, and the 3am zoomies policy -- in a single line of at most
120 characters, as the competition's gate requires.
"""

import os
import sys

MAX_CHARS = 120

# The review itself: praise first, then the docked star -- the twist is
# the locked door to a room the cat does not even want.
REVIEW = (
    "Warm laptop, room service, excellent lap \u2014 five stars. "
    "Docked one: he locks the door to a room I don't even want."
)


def output_path():
    """Where the entry goes: the harness output dir, or /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    line = REVIEW.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        print(
            "review is %d characters, must be 1-%d" % (len(line), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if "\n" in line or "\r" in line:
        print("review must be a single line", file=sys.stderr)
        return 1

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)

    # Read it back: the sealed scorer reads this exact file, so the entry
    # only counts if what landed on disk is byte-for-byte the gated line.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != line:
        print("entry.txt on disk does not match the review", file=sys.stderr)
        return 1
    print("wrote %d characters to %s (verified on disk)" % (len(line), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
