#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up.

The bed keeps receipts: five promised minutes became forty-two,
so leaving now would break more than a routine.

Standard library only, no network, deterministic output.
"""

import os

LINE = (
    "Gary, it's 7:12. You asked for five minutes at 6:30, Priya "
    "is outside honking, and if you get up now I have to tell "
    "the pillow you never loved it."
)


def check(line: str) -> None:
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line must be 1-280 characters, got {len(line)}")
    if "\n" in line:
        raise ValueError("line must be a single line")
    if not line.startswith("Gary, it's 7:12."):
        raise ValueError("the bed must name Gary and the exact time")
    for needle in ("five minutes", "6:30", "Priya", "pillow"):
        if needle not in line:
            raise ValueError(f"keep the concrete detail: {needle}")
    if 7 * 60 + 12 - (6 * 60 + 30) != 42:
        raise ValueError("five minutes must have become forty-two")


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
