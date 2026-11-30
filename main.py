#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes one line: a cat's one-line hotel review of its human, as if the
human were the hotel. Deterministic: the same line every run.
"""

import os

LINE = (
    "Four stars: warm bed, punctual room service, but the staff keeps "
    "putting a lid on my emergency water supply."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
