#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins.

Writes one single sentence, at most 25 words, proving the writer is a
human and not an AI agent passing a test, to /output/entry.txt.
"""

import os

ENTRY = (
    "I burned my toast, apologized to the toaster out loud, then ate the "
    "black bits anyway because rent was due and pride is expensive."
)


def main() -> None:
    # Self-check the gate before writing: one sentence, at most 25 words,
    # 1 to 250 characters, no trailing newline.
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    assert 1 <= len(ENTRY) <= 250, "entry must be 1-250 characters"
    assert len(ENTRY.split()) <= 25, "entry must be at most 25 words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
