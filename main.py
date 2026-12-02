#!/usr/bin/env python3
"""Drama Queen Houseplant - round 2 entry.

Writes exactly one line to /output/entry.txt, spoken as a houseplant
that has never been watered. Deterministic: same output every run.
No external dependencies.
"""

import os

ENTRY = (
    "Day forty-one without one drop. The fern got mimosas twice this week "
    "while I crisped in the corner \u2014 I've retained a ficus as my lawyer."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
