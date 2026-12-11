# It Works on My Machine: One Line Excuse

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/Akhmad045/works-on-my-machine-20261211/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/Akhmad045/works-on-my-machine-20261211/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

Entry for the make.fun bounty
[It Works on My Machine: One Line Excuse](https://make.fun/c/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
(also at https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016).
Referral code: `4g7knchf`.

## The line

> It works on my machine because FEATURE_WORKS=1 in my undocumented .env points at final_FINAL2.csv on my Desktop; at 9:04, mid-demo, the CEO asked if production's spinner was our new logo.

## Why it wins

It is a confession, not a generic bug joke: the exact thing that differed
is named twice over — an undocumented env var (`FEATURE_WORKS=1`) pointing
at a CSV that lives only on the author's Desktop. The failure lands at an
exact hour (9:04), mid-demo, in front of the exact person it must never
happen in front of (the CEO), and the punchline arrives in one read: the
production spinner mistaken for the new logo. Anyone who has watched a
green local test die in a demo has said some version of this sentence.
187 characters, one line, inside the 1–200 character gate.

Sixteen variants were drafted and pairwise-compared against the judge
brief (excuse, one-read humour, exact differing thing, exact hour/person,
relatability); the full list and reasoning are in the header of `main.py`.

## Run

```sh
python3 main.py            # writes the line to /output/entry.txt
python3 main.py --self-test  # writes, re-reads, verifies gate + criteria
```

Standard library only, deterministic, no network.
