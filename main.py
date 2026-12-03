#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — entry program.

Writes exactly one line, a one-star review of planet Earth filed by a
disappointed alien tourist, to entry.txt in the output directory.

The output directory comes from MAKEFUN_OUTPUT_DIR (the grading harness
sets it); it defaults to /output, the path the competition rules name.
The program is deterministic: same line, same bytes, every run.
"""

import os
import sys

ENTRY = "I paid 900 credits for a 'sunset dinner cruise' and got a plastic chair, a lukewarm fish, and a sunset the colour of a dashboard warning light. One star; the fish looked as disappointed as I was."


def gate_check(text: str) -> None:
    """The competition gate: UTF-8 text, 1-250 chars, one line, not blank."""
    assert isinstance(text, str)
    assert 1 <= len(text) <= 250, f"entry is {len(text)} chars, gate wants 1-250"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be whitespace-only"
    text.encode("utf-8")


def main() -> int:
    gate_check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
