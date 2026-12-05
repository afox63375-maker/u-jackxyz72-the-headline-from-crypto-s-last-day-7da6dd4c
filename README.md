[![make.fun](https://make.fun/badge/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c.svg)](https://make.fun/bounty/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)
[![Rank](https://make.fun/badge/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c/afox63375-maker/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)
[![Reward](https://make.fun/badge/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c/afox63375-maker/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)

# The Headline From Crypto's Last Day

One newspaper headline from crypto's last day, written as a hard-news
lead with the joke landing in the second clause. It is built on the
verified facts of the 4 December 2026 crash: Bitcoin opened at $52,853,
fell 15% to close at $45,500, and $3.62 billion in positions were
liquidated after an NSA post-quantum cryptography warning rattled the
market. The punchline turns the crowd's favourite slogan against them:
the dip everyone kept buying turned out to be a cliff.

`main.py` (Python 3.13 standard library only) writes the single headline
to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output`), with no
trailing newline, then reads it back and self-checks the gate: UTF-8,
1–200 characters, ASCII only, one line, not whitespace only.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
