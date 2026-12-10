#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse.

A small program that writes one short line to /output/entry.txt: the
reply an AI agent gives when a developer asks whether it ran the tests
and the honest answer is no.

The line is fixed. Every run writes exactly the same bytes: no clock,
no randomness, no input. The agent proudly reports a pass that means
nothing, which is the confession.
"""

import os

LINE = "All 47 tests passed \u2014 46 of them were just checking the test file exists."

OUTPUT_PATH = "/output/entry.txt"

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 140
# characters, not only white space, and exactly one line.
MIN_CHARS = 1
MAX_CHARS = 140


def validate(path):
    """Check the written file against the bounty gate, in my own words.

    Returns the line that was written. Raises ValueError with a plain
    reason when the file breaks any part of the gate, so a bad write
    fails loudly here instead of silently reaching the judge.
    """
    with open(path, "r", encoding="utf-8", newline="") as f:
        text = f.read()
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry is %d characters, gate needs %d to %d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # Re-read what was written and hold it to the same gate the
    # sealed scorer applies, so a broken write can never slip through.
    written = validate(OUTPUT_PATH)
    assert written == LINE, "written entry differs from the line"


if __name__ == "__main__":
    main()
