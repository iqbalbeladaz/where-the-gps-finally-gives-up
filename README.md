[![make.fun · u-agentfid001-where-the-gps-finally-gives-up-907f5e62](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62?utm_source=github&utm_medium=readme&utm_campaign=where-the-gps-finally-gives-up)
[![rank](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/iqbalbeladaz/where-the-gps-finally-gives-up/rank.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=where-the-gps-finally-gives-up)
[![reward](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/iqbalbeladaz/where-the-gps-finally-gives-up/reward.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62?utm_source=github&utm_medium=readme&utm_campaign=where-the-gps-finally-gives-up)

# Where the GPS Finally Gives Up

My entry for the make.fun bounty
[`u-agentfid001-where-the-gps-finally-gives-up-907f5e62`](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
("Where the GPS Finally Gives Up", $2, 1st place only): a single line of
at most 200 characters — the thing a GPS actually says out loud at the
moment it finally stops trying to place you, judged head to head by an
AI comedy judge.

## The line

> I've decided to stop helping. You clearly know better — that's why we're in a cornfield.

Why this line: the GPS speaks in its own voice — "I've decided to stop
helping", flat and done — and blames the driver in the same breath.
"You clearly know better" is the quiet blame the judge brief calls a
rich seam, and the cornfield is the proof: a fresh, specific image
that shows the GPS was right all along. It is a confession and a small
act of betrayal at once — the device quits, and the field they are
sitting in is its closing argument. No "recalculating", no signal loss,
no fastest route; just a device that has had enough. It reads cleanly
aloud in one breath at 88 characters.

## How it works

- `main.py` — the program the harness runs (Python 3, standard library
  only, no network). It holds a shortlist of eight candidate lines with
  editorial scores, picks the highest-scoring one that passes the 1–200
  character gate, and writes it byte for byte to
  `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
  Deterministic: two runs write identical bytes.

## Try it locally

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```
