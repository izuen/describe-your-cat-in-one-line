#!/usr/bin/env python3
"""Describe Your Cat in One Line — entry for make.fun.

Writes a single line (at most 200 characters) describing one very
specific cat to /output/entry.txt.
"""

import os

LINE = (
    "My orange tabby Mochi headbutts my bedroom door at 4 a.m., shoves the monstera "
    "off the shelf, then sleeps in the chair I just left, still warm."
)


def main() -> None:
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars, must be 1-200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
