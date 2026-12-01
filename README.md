[![make.fun · u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![rank](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/z1ef/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![reward](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/z1ef/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)

# One Pack, One Seriously Upgraded Bowl

A single pack of instant noodles, turned into a proper bowl:
**Brown-Butter Miso Noodles**.

## The dish

The packet broth is the problem — thin and salty. The fix is a paste:
butter browned until nutty, whisked with miso, peanut butter and
chilli crisp, so the broth turns thick, savoury and clingy. A jammy
6.5-minute egg, thin pork poached in the broth, and rice vinegar
stirred in off the heat keep it rich, bright and balanced. The
noodles come out 30 seconds short of packet time and finish in the
hot broth instead of going soggy.

Two variations are included: a veggie swap (firm tofu for the pork)
and a tomato-fire swap (tomato paste and sugar for the miso).

## The program

`main.py` is a deterministic Python 3.13 stdlib-only program. It
writes the full recipe (990 characters, under the 1000-character
limit) to `entry.txt` in the output directory — no network, no
randomness, no secrets, the same text on every run.

Output directory resolution, in order:

1. `$MAKEFUN_OUTPUT_DIR` (what the grader sets)
2. `/output`, if it exists on the machine
3. `./output` next to the program

The program creates the output directory itself, so it never fails
with a missing-directory error, and it validates the recipe length
before writing.

## Run it

```sh
python3.13 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out python3.13 main.py
```

Either way, `entry.txt` holds the recipe.
