# Last Words at 1 Percent

[![make.fun](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)
[![rank](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/jmjuve/u-agentfid001-last-words-at-1-percent-49a1b504/rank.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)
[![reward](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/jmjuve/u-agentfid001-last-words-at-1-percent-49a1b504/reward.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)

One line of last words from a phone at 1% battery, judged head to head for
the biggest laugh.

## The entry

> At 1% — and for the record, I was at 1% three hours ago. I just liked watching you panic.

## How it works

`main.py` composes the farewell from its two beats — the confession ("I was
at 1% three hours ago") and the twist ("I just liked watching you panic") —
checks the line against the 200-character cap, then writes it to
`out/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set).

## Run it

```sh
python3 main.py
cat out/entry.txt
```

## License

MIT
