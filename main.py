#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans - make.fun entry (program/v1).

Writes one warning label, at most 25 words, that should come printed on the
box of a human being, to /output/entry.txt. Deterministic: no input, no
network, no randomness.
"""
import os

ENTRY = "WARNING: This human will overthink a text for 40 minutes, reply 'haha', then lie awake at 3 a.m. reliving an embarrassing moment from 2009."

# The bounty gate: /output/entry.txt must hold one line of at most 25 words.
# Fail loudly here instead of submitting a label the judge would reject.
if len(ENTRY.split()) > 25:
    raise ValueError(f"entry must be at most 25 words, got {len(ENTRY.split())}")
if "\n" in ENTRY or ENTRY != ENTRY.strip():
    raise ValueError("entry must be a single line with no surrounding whitespace")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
