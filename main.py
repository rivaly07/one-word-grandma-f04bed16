#!/usr/bin/env python3
"""Write grandma's phonetic spelling of AI to a UTF-8 text file."""

import argparse
from pathlib import Path


def text():
    value = "Ayeeye"
    if not 1 <= len(value) <= 30 or value.isspace():
        raise ValueError("text must contain 1..30 non-whitespace characters")
    return value


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="/output/entry.txt")
    args = parser.parse_args()
    value = text()
    Path(args.out).write_text(value, encoding="utf-8")


if __name__ == "__main__":
    main()
