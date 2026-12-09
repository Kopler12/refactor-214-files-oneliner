#!/usr/bin/env python3
"""Write one commit message to /output/entry.txt.

A 'small refactor' that quietly touched 214 files, summed up in a
single deadpan commit line. Stdlib only, no network, no input.
"""

# The diff started as a one-line idea and came back with 214 files attached.
import os

ENTRY = "refactor: small tidy-up, 214 files \u2014 I only meant to change one line, the codebase had other plans"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
