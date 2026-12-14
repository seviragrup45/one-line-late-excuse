#!/usr/bin/env python3
"""The Funniest One-Line Late Excuse.

Writes one single-sentence late excuse: an elevator collecting side
quests floor by floor, and the politeness that kept the rider aboard.
Stdlib only, deterministic.
"""
import os
import sys

ENTRY = (
    "Sorry I'm late — my elevator stopped at every floor collecting "
    "side quests, and leaving early felt rude."
)


def validate(text):
    # Gate checks run before any file is written.
    assert text == text.strip() and text, "entry must be non-empty, unpadded"
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.endswith("."), "entry must be a complete sentence"
    text.encode("utf-8")


def main():
    validate(ENTRY)
    out = (
        sys.argv[1]
        if len(sys.argv) > 1
        else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    )
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
