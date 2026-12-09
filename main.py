#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line (at most 199 characters) to /output/entry.txt: the review
a cat would write about its human's life choices, in the cat's own voice.

Deterministic, standard library only, no network, no input files.
"""

import os

LINE = (
    "My human traded his twenties for a job title, his money for a bed I "
    "sleep beside, and his evenings for a screen I sit on. "
    "Two stars; the box was five."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
