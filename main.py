"""One-star verdict from a visitor who paid for a sunset cruise.

Running this script checks the review line against the competition's
entry rules, then saves it as entry.txt and echoes it to the terminal.
The review itself never changes between runs.
"""

import os
import sys

REVIEW = (
    "I paid 900 credits for a 'sunset dinner cruise' and got a plastic "
    "chair, a lukewarm fish, and a sunset the colour of a dashboard "
    "warning light. One star; the fish looked as disappointed as I was."
)

OUT_NAME = "entry.txt"


def _sentence_count(text):
    total = 0
    for mark in ".!?":
        total += text.count(mark)
    return total


def _check_review(text):
    if not isinstance(text, str):
        raise ValueError("the review must be text, not another type")
    if text.strip() == "":
        raise ValueError("the review cannot be empty or only spaces")
    if text != text.strip():
        raise ValueError("the review must not start or end with spaces")
    if all(ch in ".,!?;:'\"-–—()[]{}" for ch in text):
        # A line of punctuation alone has no verdict in it: the one-star
        # review only counts if it actually says something.
        raise ValueError("the review cannot be only punctuation")
    if len(text) > 250:
        raise ValueError(
            "the review is %d characters; the limit is 250" % len(text)
        )
    if len(text) < 1:
        raise ValueError("the review needs at least one character")
    if "\n" in text or "\r" in text:
        raise ValueError("the review must fit on a single line")
    if _sentence_count(text) > 2:
        raise ValueError("the review may contain at most two sentences")


def _write_review(text, folder):
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, OUT_NAME)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return target


def main():
    _check_review(REVIEW)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = _write_review(REVIEW, folder)
    print(REVIEW)
    print("saved to %s" % path, file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
