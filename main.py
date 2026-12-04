#!/usr/bin/env python3
"""Bitcoin price forecast for the close of 6 December 2026.

Writes one short, definite forecast to /output/entry.txt.

The call (written 4 December 2026, after the 3 December crash):
Bitcoin fell ~12% on 3 December to an intraday low of $50,855, driven by
US quantum-encryption warnings, with about $2.6B of leveraged longs
liquidated. The $50,000 round-number level held through the flush, which
cleared the leveraged sellers. With forced selling spent, the natural
next move is a relief bounce toward the $55,000 level the crash broke
down through. The call sits just below that breakdown level at $54,000:
a bounce that does not claim a full reclaim. The call is wrong on a
daily close below $50,000, which would open the way toward $47,000;
$1,500 of room is allowed either way.
"""

import os

FORECAST = (
    "Bitcoin closes 6 December at $54,000. "
    "The quantum-warning flush to $50,855 wiped out $2.6B of leveraged "
    "longs and $50,000 held, so forced selling is spent and a relief "
    "bounce to $55,000 follows. "
    "Wrong on a daily close below $50,000; $1,500 of room either way."
)


def main() -> None:
    text = FORECAST
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
