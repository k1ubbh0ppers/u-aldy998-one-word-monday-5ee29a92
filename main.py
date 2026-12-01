#!/usr/bin/env python3
"""One Word Monday — make.fun entry.

Monday summed up in a single word, written to /output/entry.txt.

The pick is "Buffering": on a Monday morning the brain is still
loading the week, the way a video stalls on its first frames.
The program below is plain stdlib, talks to no network, reads no
files and rolls no dice, so every run writes the same bytes.
"""

import os
import sys

PICK = "Buffering"
LO = 1
HI = 16
OUT_DIR = "/output"
FILE_NAME = "entry.txt"


class GateError(Exception):
    """Raised when the chosen word breaks the sealed scorer's gate."""


def entry_path():
    """Where the sealed scorer looks for the entry text."""
    return os.path.join(OUT_DIR, FILE_NAME)


def validate(candidate):
    """Refuse anything that is not one word of 1-16 characters."""
    if len(candidate.split()) != 1:
        raise GateError("entry must be exactly one word")
    if "\r" in candidate or "\n" in candidate:
        raise GateError("entry must fit on one line")
    if not candidate.strip():
        raise GateError("entry cannot be blank")
    if not LO <= len(candidate) <= HI:
        raise GateError(
            "entry is %d characters, gate allows %d-%d" % (len(candidate), LO, HI)
        )


def report(word):
    """Short human-readable summary printed after a good run."""
    return 'entry ok: "%s" (%d characters, one word, gate %d-%d)' % (
        word,
        len(word),
        LO,
        HI,
    )


def save(word):
    """Write the word, falling back to a relative path if needed."""
    target = entry_path()
    try:
        os.makedirs(OUT_DIR, exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="") as handle:
            handle.write(word)
    except OSError:
        local = os.path.join("output", FILE_NAME)
        os.makedirs("output", exist_ok=True)
        with open(local, "w", encoding="utf-8", newline="") as handle:
            handle.write(word)


def main():
    word = PICK.strip()
    try:
        validate(word)
    except GateError as problem:
        print("gate failed: %s" % problem, file=sys.stderr)
        sys.exit(1)
    save(word)
    print(report(word))


if __name__ == "__main__":
    main()
