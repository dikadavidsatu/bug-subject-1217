#!/usr/bin/env python3
"""Write the one-line bug-report subject entry to entry.txt.

The entry is a single subject line (<= 200 characters, no trailing
newline) for a software bug report where the reporter is plainly the
one at fault: the printer did exactly what it was told, 47 times over,
because the first click felt ignored. It is assembled below from its
three beats (symptom, confession, motive) around one shared count.
"""

import os
from pathlib import Path

# The blunder, in one number: the copy count and the number of Print
# presses are the same figure, because the second caused the first.
# Building both halves from this single constant keeps that confession
# honest -- the two numbers can never drift apart.
COPIES = 47

# Subject-line structure, three beats:
#   1. symptom    -- what the machine visibly did
#   2. confession -- what the reporter actually did (same count)
#   3. motive     -- the petty impatience that explains it
SYMPTOM = f"Printer printed {COPIES} copies"
CONFESSION = f"I pressed Print {COPIES} times"
MOTIVE = "when the first click felt ignored"

ENTRY = f"{SYMPTOM} because {CONFESSION} {MOTIVE}"

MAX_CHARS = 200


def validate(entry: str) -> None:
    """Enforce the competition's shape rules before anything is written."""
    # Cap: at most 200 characters for the whole subject line.
    assert 0 < len(entry) <= MAX_CHARS, (
        f"entry is {len(entry)} chars, cap is {MAX_CHARS}"
    )
    # Single line: no newline or carriage return anywhere, so the file
    # holds exactly one subject line with no trailing newline added.
    assert "\n" not in entry and "\r" not in entry, (
        "entry must be a single line"
    )
    # No padding: leading/trailing whitespace would waste the cap and
    # look sloppy in a subject line.
    assert entry == entry.strip(), "entry must not have outer whitespace"
    # The confession only lands if both counts agree.
    assert entry.count(str(COPIES)) == 2, "copy count must appear twice"


def main() -> None:
    validate(ENTRY)

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
