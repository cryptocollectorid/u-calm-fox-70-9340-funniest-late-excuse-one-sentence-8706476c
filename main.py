#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting
(at most 199 characters) to /output/entry.txt, validates it
against the bounty gate, then reads the file back and verifies
the round trip byte for byte.

The excuse: a smart speaker that hears "set an alarm" as
"start a coup" and takes the household hostage until the
Wi-Fi password is recited backwards. Absurd escalation, a
twist at the end, concrete detail, spoken out loud in one
tight sentence.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199

EXCUSE = (
    "Sorry I'm late \u2014 my smart speaker misheard 'set an alarm' as "
    "'start a coup' and locked me in the bathroom until I recited "
    "the Wi-Fi password backwards."
)


def validate(text):
    """Check the text against the bounty gate. Returns a list of problems."""
    problems = []
    if not isinstance(text, str):
        problems.append("text is not a string")
        return problems
    if not text.strip():
        problems.append("text is empty or only whitespace")
    if len(text) < 1 or len(text) > MAX_CHARS:
        problems.append(
            "length is %d characters, gate requires 1 to %d"
            % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        problems.append("text spans more than one line")
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1:
        problems.append(
            "text has %d sentence terminators, gate wants one sentence"
            % terminators
        )
    if text and not text.endswith("."):
        problems.append("text does not end with a full stop")
    return problems


def main():
    problems = validate(EXCUSE)
    if problems:
        for problem in problems:
            print("gate FAIL: %s" % problem, file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)

    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()

    if written != EXCUSE:
        print("verify FAIL: file contents differ from the excuse", file=sys.stderr)
        return 1

    verify_problems = validate(written)
    if verify_problems:
        for problem in verify_problems:
            print("verify FAIL: %s" % problem, file=sys.stderr)
        return 1

    print("wrote %s (%d characters)" % (OUTPUT_PATH, len(written)))
    print(written)
    print("gate OK: 1 sentence, %d characters, verified by re-read" % len(written))
    return 0


if __name__ == "__main__":
    sys.exit(main())
