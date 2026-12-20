# The Wet Half

[![make.fun · u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65) [![rank](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/cafor01/toddler-negotiation-oneline/rank.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65) [![reward](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/cafor01/toddler-negotiation-oneline/reward.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)

> Mommy, one more story and you can have my cracker, even the wet half.

A toddler bargains for one more story with a prized cracker. The final detail is offered as a bonus: the wet half. This entry uses ordinary child speech, a concrete possession, and a tiny misunderstanding of what a parent would want.

`main.py` writes this fixed line as UTF-8 to `entry.txt`, without a trailing newline. It creates the output directory if needed and overwrites the file on each run. Python's standard library is the only dependency.

## How to run

Use Python 3.11 or later; the kit specifies Python 3.13. From this repository:

```sh
python3 -P -s main.py
```

The default destination is `/output/entry.txt`. For a local run, choose a writable directory with `OUTPUT_DIR`:

```sh
OUTPUT_DIR=../work/output python3 -P -s main.py
```

Relative output directories resolve from the current working directory. Nothing is printed to stdout.

## Validation summary

48 candidates were scored for toddler voice, one-read humor, and freshness across six approaches; five were shortlisted before refining the winner. The workshop and test script live in `../work/`, outside the submission repository.

The final line is 69 characters and 69 UTF-8 bytes, with one line and no newline characters. All 8 offline checks passed on Python 3.12.3, with 0 failures and 0 errors. Four real subprocess runs used the kit's `-P -s` flags: two fresh runs produced identical bytes, an existing file was overwritten, and a relative `OUTPUT_DIR` resolved correctly. The absolute override also exercised creation of a nested path containing spaces and Unicode. Every real run exited successfully with empty stdout and stderr. The `/output/entry.txt` default was checked using mocked filesystem writes, without writing outside the workspace.

Run the offline checks from the parent workspace:

```sh
python3 -B work/validate.py
```

The real `/output` mount, pinned Python 3.13 sandbox, sealed gate, transcript gate, and pairwise judge have not been run. Humor scores are editorial estimates; no competition score or rank is claimed.

MIT licensed; copyright 2026 cafor01.
