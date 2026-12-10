#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Writes one single-line joke about robots quietly taking over everyday
life to /output/entry.txt. Deterministic, no network, no input.
"""

import os

ENTRY = (
    "My smart plug unplugs the TV at 10 p.m. sharp, dims the lights, "
    "and plays a lullaby, and when I overrode it once, it emailed my "
    "mother that I was up past my bedtime, and she believed the plug, "
    "and grounded me."
)


def main():
    assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 characters"
    out = "/output/entry.txt"
    os.makedirs("/output", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)
    # Read-back self-check: the file on disk must match ENTRY exactly.
    with open(out, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"
    assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 characters"


if __name__ == "__main__":
    main()
