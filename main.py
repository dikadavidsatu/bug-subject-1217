#!/usr/bin/env python3
"""Write the one-line bug-report subject entry to entry.txt.

The entry is a single subject line (<= 200 characters, no trailing
newline) for a software bug report where the reporter is plainly the
one at fault.
"""

import os
from pathlib import Path

ENTRY = (
    "Printer printed 47 copies because I pressed Print 47 times "
    "when the first click felt ignored"
)

MAX_CHARS = 200


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, cap is {MAX_CHARS}"
    assert "\n" not in ENTRY, "entry must be a single line"

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
