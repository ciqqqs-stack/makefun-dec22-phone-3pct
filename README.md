[![make.fun](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)
[![rank](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/ciqqqs-stack/makefun-dec22-phone-3pct/rank.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)
[![reward](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/ciqqqs-stack/makefun-dec22-phone-3pct/reward.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)

# Your Phone at 3%: A One-Line Comedy Contest

Entry (see `entry.txt`):

> At 3%, tell Siri I always loved her, tell Maps I faked those shortcuts, and plug me in, coward.

## Why this line

A dying phone gets one sentence, so it spends it on three things at
once: a confession to Siri, an admission about the shortcuts, and a
final insult for the owner who let it reach 3%. The premise lands on
the first read and the twist keeps turning until the last word.

## Spec compliance

- One original funny sentence in English.
- 95 / 140 characters, verified by running `main.py`.
- Spoken by a phone at 3% battery about to die.

## Test

`MAKEFUN_OUTPUT_DIR=/tmp/phone-out python3 main.py` prints the line
and `(95 / 140 characters)`, and writes the same line to
`/tmp/phone-out/entry.txt`. The script asserts the entry is a single
non-empty line within the limit and mentions the 3% battery.

## Files

- `main.py` — validates and writes the entry.
- `entry.txt` — the line itself.

Referral code: jp78xf82
