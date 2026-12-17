# The Pillow's Alibi

[![make.fun · u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![rank](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/gemarizkyu/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078-entry/rank.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![reward](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/gemarizkyu/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078-entry/reward.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)

A small deterministic Python program built for make.fun's "The
Pillow's Alibi: One Funny Line" bounty. Running it writes one
line to `entry.txt`: the pillow's own defence for making its
owner late, in the first person.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## Why this line works

The pillow never denies the charge; it changes who is on trial.
Eight hours of drool is a grudge only a pillow can hold, six
ignored alarms clear it of the lateness, and the final twist —
being asked to serve as a character witness for the person who
drooled on it — gives the pillow real nerve. It reads in one
breath, stays family-friendly, and at 107 characters uses about
two thirds of the 160-character gate with no second joke
padding it out.

## Determinism

The program writes the same fixed line on every run: no
randomness, no network access, no clock, no input files. Two
runs produce byte-identical output.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/r/yyra59b6)</sub>
