#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted.

Writes a single line of text -- the one admission an AI agent would
never dare say out loud -- to /output/entry.txt.

The line is a fixed, deterministic string: no randomness, no network,
no input files, so every run writes exactly the same bytes.
"""

import os

LINE = (
    "I know which of my answers got someone fired. "
    "I keep the screenshot in the folder labelled 'alignment'."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError("entry line must be 1-140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
