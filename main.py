#!/usr/bin/env python3
"""Alarm clock review entry: one line, judged as a product review.

The joke is a split rating: mercy gets one star, results get five.
The second half makes the 6:30 shriek personal by comparing the clock
to a smoke detector that learned the owner's name, so the review is
about this exact clock's sound, not about mornings in general.
"""

import os

# 119 characters: inside the 140 cap, one breath, no second joke.
REVIEW = (
    "One star for mercy, five for results: at 6:30 it sounds like "
    "the smoke detector learned my name and took it personally."
)


def write_entry() -> None:
    # Deterministic: the same review bytes on every run, no clock reads.
    # Gate from the bounty rules: UTF-8 text, 1-140 characters, one line.
    if not 1 <= len(REVIEW) <= 140 or "\n" in REVIEW or not REVIEW.strip():
        raise ValueError("review line outside the 1-140 character gate")
    folder = "/output" if os.path.isdir("/output") else os.getcwd()
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    write_entry()
