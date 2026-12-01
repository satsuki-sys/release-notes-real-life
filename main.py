#!/usr/bin/env python3
"""Release Notes From Real Life — writes one brutally honest changelog line.

Deterministic: the same single line on every run, Python 3.13 stdlib only.
The entry is validated against the competition gate (1-160 characters,
not only whitespace) before it is written.
"""

import os
import sys

ENTRY = (
    "v1.0.3: Fixed fridge opened 11 times after midnight "
    "for a snack that was never installed. #BUG-7712"
)


def main() -> None:
    if not (1 <= len(ENTRY) <= 160) or not ENTRY.strip():
        print(f"entry fails the 1-160 character gate: {len(ENTRY)} chars",
              file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
