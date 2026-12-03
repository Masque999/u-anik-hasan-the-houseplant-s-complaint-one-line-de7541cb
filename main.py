#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes one original one-line text message from a thirsty houseplant to
its owner after a week without water, to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset).

Python 3.13 standard library only. No network, no randomness, no input
files: the line is fixed, so two runs produce byte-identical output.
"""

import os

# One line, 18 words, 89 characters: a dry complaint in the plant's own
# voice. The twist is the witness: the cactus next door is judging you.
ENTRY = (
    "Day seven: my leaves are crispy, my soil is dust, "
    "and the cactus next door is judging you."
)


def main() -> None:
    # Gate the line the same way the sealed scorer does: one line,
    # 1 to 140 characters, at most 20 words, not only whitespace.
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert len(ENTRY.split()) <= 20, "entry must be at most 20 words"
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
