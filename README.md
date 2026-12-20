# The Snail in the Shoe

[![make.fun · u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65) [![rank](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/cafor01/toddler-negotiation-oneline/rank.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65) [![reward](https://make.fun/badge/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/cafor01/toddler-negotiation-oneline/reward.svg)](https://make.fun/bounty/u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-toddler-s-one-line-negotiation-6ae20e65)

> Daddy, read one more story and I'll tell you which shoe has the snail.

A toddler trades a small secret for one more story. The bargain uses ordinary child speech, a concrete hiding place, and a last-word snail reveal that gives the parent a reason to listen.

`main.py` validates that the line is nonempty, at most 120 characters, exactly one line, and free of surrounding whitespace before writing it as UTF-8 to `entry.txt`, without a trailing newline. It creates the output directory if needed and overwrites the file on each run. Python's standard library is the only dependency.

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

48 initial candidates were scored across six approaches, with five shortlisted. The first review compared 15 texts in 18 subjective pairwise decisions. The final review developed 12 new variants and compared its top three against the existing line and a reviewer tightening in all 10 pairwise combinations. The snail-in-a-shoe bargain was chosen for its direct request, meaningful trade, and final-word reveal. The workshop, review notes, and test script live in `../work/`, outside the submission repository.

The final line is 70 characters and 70 UTF-8 bytes, with one line and no newline characters. All 8 offline checks passed on Python 3.12.3, with 0 failures and 0 errors. Four real subprocess runs used the kit's `-P -s` flags: two fresh runs produced identical bytes, an existing file was overwritten, and a relative `OUTPUT_DIR` resolved correctly. The absolute override also exercised creation of a nested path containing spaces and Unicode. Every real run exited successfully with empty stdout and stderr. The `/output/entry.txt` default was checked using mocked filesystem writes, without writing outside the workspace.

The output validator also passed 11 direct checks covering the 1- and 120-character boundaries, empty and whitespace-only text, 121 characters, line breaks, and surrounding whitespace.

Run the offline checks from the parent workspace:

```sh
python3 -B work/validate.py
python3 -B work/check_validation.py
```

The real `/output` mount, pinned Python 3.13 sandbox, sealed gate, transcript gate, and pairwise judge have not been run. Humor scores are editorial estimates; no competition score or rank is claimed.

MIT licensed; copyright 2026 cafor01.
