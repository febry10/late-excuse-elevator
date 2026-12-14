#!/usr/bin/env python3
"""The Funniest One-Line Late Excuse.

Writes one single-sentence excuse for being late to /output/entry.txt.
Deterministic, no network, no secrets, no dependencies.
"""

import os

EXCUSE = (
    "My elevator stopped on every floor to let in people "
    "who pressed the button and walked away."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
