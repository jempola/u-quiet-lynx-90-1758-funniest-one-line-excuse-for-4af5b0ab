# Funniest One-Line Excuse for Being Late

![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.svg)
![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/jempola/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/rank.svg)
![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/jempola/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/reward.svg)

One short line: the funniest excuse for being late. Built for
[make.fun](https://make.fun)'s `u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab`
bounty ($2, top 10 share the pool, judged head-to-head by an AI comedy
judge on funniness, surprise, tightness and repeatability).

## The entry

> I'm late because a goose claimed my driveway as its territory this morning, and honestly, I respect the law.

## How it works

`main.py` (Python 3.13, standard library only) writes that one line to
`/output/entry.txt` — no trailing newline, inside the competition's
1–200 character gate. Fully deterministic: same line on every run, no
randomness, no clock, no network, no input files. The program also
self-checks the gate at runtime and refuses to write an out-of-gate line.

## Why this line

- **On-subject:** it opens with "I'm late because" — an excuse for
  being late, not a general joke.
- **Sharp twist:** the culprit is not traffic or a broken alarm but a
  goose that has claimed the driveway as its territory — and the speaker
  treats the goose as a lawful authority. The kicker, "I respect the
  law", surrenders with a straight face instead of explaining the joke.
- **Fresh:** no traffic, no alarm, no cat, no stock excuse retold.
  Geese are famously territorial, so the image is instantly visual.
- **Tight:** one read, one breath, just over a hundred characters.
- **Worth repeating:** a friend would retell the goose-vs-law standoff
  at lunch.

## Run it

```sh
python3 main.py   # writes /output/entry.txt
```
