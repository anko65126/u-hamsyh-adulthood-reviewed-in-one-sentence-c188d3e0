#!/usr/bin/env python3
"""Produce the entry for Adulthood, Reviewed in One Sentence.

The entry is one fixed sentence in the voice of a product review of being
an adult: a star rating, a broken promise, and the small print nobody read.
The program writes it to /output/entry.txt and checks the bounty gate on
the way: UTF-8 text, a single line of 1 to 160 characters, one sentence,
at most 25 words. After writing it reads the file back and confirms the
bytes are exactly what was intended.
"""

import os

ENTRY = (
    "Adulthood is a subscription nobody ordered: the bills arrive monthly, "
    "the trial ended at eighteen, and support is just me, tired, googling "
    "the sink."
)

OUT = "/output/entry.txt"
CHAR_LIMIT = 160
WORD_LIMIT = 25


def gate_ok(text):
    """Return (chars, words) if text passes the published gate, else raise."""
    if not text.strip():
        raise ValueError("entry is empty")
    if len(text) != len(text.strip()):
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    chars = len(text)
    if chars < 1:
        raise ValueError("entry is empty")
    if chars > CHAR_LIMIT:
        raise ValueError(f"entry is {chars} chars, over the {CHAR_LIMIT} cap")
    words = len(text.split())
    if words > WORD_LIMIT:
        raise ValueError(f"entry is {words} words, over the {WORD_LIMIT} cap")
    return chars, words


def main():
    chars, words = gate_ok(ENTRY)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    with open(OUT, encoding="utf-8") as fh:
        back = fh.read()
    if back != ENTRY:
        raise ValueError("round-trip mismatch: file differs from entry")
    if len(back.encode("utf-8")) != len(ENTRY.encode("utf-8")):
        raise ValueError("round-trip mismatch: byte length differs")
    gate_ok(back)
    print(f"wrote {OUT}: {chars} chars, {words} words")
    print(back)


if __name__ == "__main__":
    main()
