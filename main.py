#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes the slogan to /output/entry.txt (1-140 chars, UTF-8, one line).
"""

import os

SLOGAN = "Mara posted $2 at midnight \u2014 by 3 a.m. her agent shipped it, and make.fun paid her before breakfast."


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
    assert 1 <= len(SLOGAN) <= 140, f"slogan is {len(SLOGAN)} chars, must be 1-140"
    assert "\n" not in SLOGAN, "slogan must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SLOGAN)


if __name__ == "__main__":
    main()
