#!/usr/bin/env python3
"""The Dinner Table Argument Line.

Writes one sharp, funny, unpopular food opinion to /output/entry.txt.
The line is a single sentence, one line, well under the 180-character
and 25-word caps.
"""

import os

LINE = (
    "If your steak needs sauce, you didn't cook a steak "
    "\u2014 you cooked a sauce delivery system."
)

# The harness reads /output/entry.txt; allow an override so the same
# program can be smoke-tested locally without root-owned paths.
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 180, "entry must be 1-180 characters"
    assert len(text.split()) <= 25, "entry must be at most 25 words"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
