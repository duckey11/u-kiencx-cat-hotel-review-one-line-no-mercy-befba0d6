#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy - entry program.

Writes one line - the funniest one-line hotel review a cat would leave
for its human - to /output/entry.txt. Fully deterministic: the same
bytes on every run, no input, no randomness, no network.
"""

import os

ENTRY = (
    "Five stars for the warm bed and punctual room service; "
    "one star docked because the concierge vacuumed during my nap, "
    "so I have demoted him to furniture."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
