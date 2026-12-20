#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner.

Writes a single text message -- the first one a mom ever sends --
to /output/entry.txt for the make.fun judge.
"""

import os
import sys

# The line, beat by beat: all caps because she cannot find the
# shift key, "DEAR MICHAEL" because texting still feels like a
# letter, a secret meant for one kid -- then the typing bubble
# gives away that it landed in the family group chat, and she
# signs it anyway, because of course she signs it.
MESSAGE = (
    "DEAR MICHAEL, I AM TEXTING. "
    "DO NOT TELL YOUR SISTER SHE'S MY FAVORITE. "
    "WHY IS SHE TYPING. LOVE, MOM"
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120


def main() -> int:
    line = MESSAGE.strip()
    if not line or len(line) > MAX_CHARS:
        print(f"refusing to write {len(line)} chars", file=sys.stderr)
        return 1
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError as exc:
        print(f"could not write {OUTPUT_PATH}: {exc}", file=sys.stderr)
        return 1
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
