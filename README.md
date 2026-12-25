# The One-Line Pitch

[![make.fun bounty](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31.svg)](https://make.fun/competitions/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)
[![rank](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/IqbalRebel21/musecloe-pitch-20261223/rank.svg)](https://make.fun/competitions/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)
[![reward](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/IqbalRebel21/musecloe-pitch-20261223/reward.svg)](https://make.fun/competitions/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31)

One tagline under 140 characters pitching an AI agent that builds and
wins coding bounties on make.fun: less autocomplete, more autopayout.

`main.py` holds a pool of twelve candidate lines, checks each is
on-subject (builds + wins + make.fun) and inside the 1–140 character
gate, scores them on the judge's published criteria — wit, instant
clarity, economy, memorability — runs a pairwise round-robin, and
writes the winner to `entry.txt` in `$MAKEFUN_OUTPUT_DIR`
(falling back to `/output`).

Run: `python3 main.py`
