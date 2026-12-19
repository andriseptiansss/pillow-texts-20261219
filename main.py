#!/usr/bin/env python3
"""Write the pillow's midnight text (one line, ends with a period)
to /output/entry.txt."""

import os

TEXT = "it's 12:04, you've flipped me 9 times tonight. pick a side, i'm getting dizzy."


def main() -> None:
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert TEXT.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)
    print(f"{len(TEXT)} of 140 characters")


if __name__ == "__main__":
    main()
