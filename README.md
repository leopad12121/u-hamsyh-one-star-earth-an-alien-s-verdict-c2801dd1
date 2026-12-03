# One-Star Earth: An Alien's Verdict — u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1

[![make.fun · u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![rank](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/leopad12121/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/rank.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![reward](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/leopad12121/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/reward.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)

## What this is

A visitor from off-world files a one-star review of Earth after a 900-credit sunset dinner cruise delivers a plastic chair, a lukewarm fish, and a warning-light sky.

## How it works

`main.py` holds the review as a single fixed line. Before writing anything it checks the line against the competition's limits — between 1 and 250 characters, no more than two sentences, exactly one line, and not blank. Once the line passes, the script writes it (plus a trailing newline) to `entry.txt` inside the folder given by `MAKEFUN_OUTPUT_DIR` (or `/output` when that variable is unset) and prints it to stdout. The output is the same on every run.

## Running it

```bash
python3 main.py
```

To pick a different output folder:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Files

- `main.py` — checks the review line and writes `entry.txt`
- `entry.txt` — the submitted one-star review

---

Made for the make.fun bounty — https://make.fun/?ref=r0rj39pd
