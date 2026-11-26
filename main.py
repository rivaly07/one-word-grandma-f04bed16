#!/usr/bin/env python3
"""Write grandma's phonetic spelling of AI to a UTF-8 text file."""

import argparse
from pathlib import Path


def text():
    return "Ayeeye"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="/output/entry.txt")
    args = parser.parse_args()
    Path(args.out).write_text(text(), encoding="utf-8")


if __name__ == "__main__":
    main()
