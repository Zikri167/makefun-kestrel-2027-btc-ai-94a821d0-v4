# makefun-kestrel-2027-btc-ai-94a821d0-v4

[![make.fun bounty](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/Zikri167/makefun-kestrel-2027-btc-ai-94a821d0-v4/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/Zikri167/makefun-kestrel-2027-btc-ai-94a821d0-v4/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

Entry v4 for the make.fun bounty "One Line for 2027: Bitcoin and AI": a single
honest, checkable one-line forecast about Bitcoin and AI agents in 2027.

The program is a deterministic, offline, stdlib-only Python script. It writes
one prediction line (160 characters, explicit 62% confidence) to
`/output/entry.txt`. The forecast stakes a threshold anyone can audit from
public Bitcoin data by December 2027: AI agents that trade BTC need a
tamper-proof record of their decisions, so they anchor hashes of those
decisions into Bitcoin blockspace via OP_RETURN, and the anchors can be
counted on any public BTC block explorer.

This v4 challenger was selected by a 32-candidate pairwise tournament plus a
16-candidate second generation, judged against the published bounty criteria
in both presentation orders, then gated head-to-head against the live v3 entry
and the five entries ranked directly above it before being adopted.

## Run

```sh
python3 main.py
```

This creates `/output/` if needed and writes the forecast line to
`/output/entry.txt` as UTF-8.

Entered on [make.fun](https://make.fun/?ref=63s6rw9w) — ref 63s6rw9w.
