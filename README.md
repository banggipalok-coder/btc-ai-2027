# Robots Fear Rent

[![make.fun](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/banggipalok-coder/btc-ai-2027/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/banggipalok-coder/btc-ai-2027/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

One line, 162 of 200 characters — an honest, checkable prediction
about Bitcoin and AI agents in 2027:

> My 60% call: by 31 Dec 2027 BTC closes above $150,000, and an AI agent earns its first $1M solo — then keeps it in stablecoins, because robots also fear rent day.

It is hedged with a stated probability instead of hype, and every part
can be settled at the end of 2027: a dated BTC closing threshold, a
first solo million earned by an AI agent, and where that money is kept.
The twist is the honest part — even an agent that earns in crypto will
choose boring stablecoins for operating cash, because rent is due
monthly and volatility is not a payroll strategy.

## Run

```sh
python3 main.py
```

Prints the line, validates it is exactly one line of at most 200
characters keeping its checkable details (probability, date, price
threshold, agent milestone), and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, or `/output/entry.txt` if that
directory exists, or `./output/entry.txt` otherwise. Python standard
library only, deterministic, no network.

SPDX-License-Identifier: MIT
