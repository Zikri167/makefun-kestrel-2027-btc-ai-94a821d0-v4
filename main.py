#!/usr/bin/env python3
"""Entry v4 for the make.fun bounty "One Line for 2027: Bitcoin and AI".

Writes one honest, checkable forecast line about Bitcoin and AI agents in
2027 to /output/entry.txt. Deterministic, offline, stdlib only.

The forecast: autonomous agents that trade BTC need a tamper-proof record
of what they decided and when, so they anchor hashes of their own trade
decisions into Bitcoin blockspace. Anyone can count those OP_RETURN
anchors on a public explorer, which makes the claim auditable by the end
of 2027 without trusting any private aggregate.
"""

import os

LINE = (
    "62% by 31 Dec 2027: AI agents anchor 10,000+ hashes of their own BTC "
    "trade decisions via OP_RETURN within one month, countable on any "
    "public BTC block explorer."
)


def check(line: str) -> None:
    # The bounty gate wants exactly one line of 1-200 UTF-8 characters.
    assert "\n" not in line, "forecast must stay on a single line"
    assert 1 <= len(line) <= 200, f"forecast length {len(line)} out of range"
    assert line.strip(), "forecast must not be blank"


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
