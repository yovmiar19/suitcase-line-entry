#!/usr/bin/env python3
"""One Line From Your Suitcase After the Trip.

Writes a single line, spoken by the suitcase itself a week after
coming home, to /output/entry.txt as UTF-8 with no trailing newline.
"""

import os

# Two beats, punchline last: a week unopened by the door, then what it
# has been marinating in -- the damp swimsuit and unwanted souvenirs.
LINE = (
    "Day seven by the door, still zipped shut, marinating in a "
    "damp swimsuit and souvenirs I never asked to carry."
)

OUTPUT_PATH = "/output/entry.txt"

# Bounty contract: a single line of 1-160 characters, no trailing newline.
MIN_CHARS = 1
MAX_CHARS = 160


def validate_line(line: str) -> None:
    """Fail loudly if the line would break the bounty contract."""
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        f"line must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(line)}"
    )
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line == line.strip(), "line must not have leading/trailing whitespace"
    assert line.isascii(), "line must be plain ASCII so chars == bytes"


def main() -> None:
    validate_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
