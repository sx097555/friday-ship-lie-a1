"""The Friday Ship Lie-Off entry.

Writes one line (<=140 chars): the most convincing lie a developer tells
themselves right before shipping on a Friday.

The gate requires /output/entry.txt to be UTF-8 text of 1 to 140
characters, not only white space, so the entry is checked here before
it is written.
"""

import os

ENTRY = "The bug only happens if someone clicks that button twice in a row, and nobody clicks anything twice on a Friday."


def main():
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        raise ValueError(f"entry must be 1-140 non-blank chars, got {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
