#!/usr/bin/env python3
"""One Line From Your Suitcase After the Trip.

Writes a single line, spoken by the suitcase itself a week after
coming home, to /output/entry.txt as UTF-8 with no trailing newline.
"""

import os

LINE = (
    "Day seven by the door, still zipped shut, marinating in a "
    "damp swimsuit and souvenirs I never asked to carry."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
