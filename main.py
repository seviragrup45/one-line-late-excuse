#!/usr/bin/env python3
"""Write the one-line late excuse entry for the make.fun contest.

The gate wants /output/entry.txt as UTF-8, 1-160 characters, a single
line, and one complete sentence. This script keeps the entry as a plain
constant (no randomness, no clock, no network) so every run produces
byte-identical output, validates it against the gate rules, and only
then writes it.

Output path resolution, in order:
  1. argv[1] if given
  2. the ENTRY_OUTPUT environment variable if set
  3. /output/entry.txt
"""

import os
import sys
from pathlib import Path

# The joke: a relatable setup (keys put "somewhere safe") paid off by
# treating past-me as an uncooperative witness who will not reveal the
# hiding place. "Refusing to testify" lands harder and shorter than
# spelling out a whole witness-protection program, so the punchline is
# the last three words and nothing trails after it. It also avoids the
# usual traffic/alarm/dog cliches entirely.
ENTRY = (
    "Sorry I'm late \u2014 I put my keys somewhere safe, and past me is "
    "now refusing to testify."
)

DEFAULT_OUTPUT = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160
SENTENCE_ENDINGS = (".", "!", "?")


def validate(entry: str) -> None:
    """Raise ValueError if the entry would fail the contest gate."""
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(entry)}"
        )
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing padding")
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in entry):
        raise ValueError("entry must not contain control characters or tabs")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    if not entry.endswith(SENTENCE_ENDINGS):
        raise ValueError("entry must be a complete sentence ending in . ! or ?")
    # One sentence only: no sentence-ending mark before the final one,
    # and enough words that it reads as a sentence rather than a fragment.
    if any(mark in entry[:-1] for mark in SENTENCE_ENDINGS):
        raise ValueError("entry must be exactly one sentence")
    if len(entry.split()) < 3:
        raise ValueError("entry is too short to be a complete sentence")
    # Must be encodable as UTF-8 (rejects lone surrogates and the like).
    entry.encode("utf-8")


def output_path(argv: list[str]) -> Path:
    if len(argv) > 1 and argv[1]:
        return Path(argv[1])
    env_path = os.environ.get("ENTRY_OUTPUT")
    if env_path:
        return Path(env_path)
    return Path(DEFAULT_OUTPUT)


def main(argv: list[str] | None = None) -> int:
    args = sys.argv if argv is None else argv
    validate(ENTRY)
    target = output_path(args)
    target.parent.mkdir(parents=True, exist_ok=True)
    # Write exact UTF-8 bytes with no trailing newline added, so the
    # file content is precisely the validated one-line entry.
    target.write_bytes(ENTRY.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
