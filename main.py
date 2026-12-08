"""make.fun entry: Prediction — Solana's Lowest Price in the Next 24 Hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a few words on why.

Price chosen from live market data verified at build time (2026-12-08
14:35 UTC, CoinGecko): SOL spot $59.95, 24h high $62.13, 24h low $58.72.
The call: $56.40, a sweep of the $58 support cluster after the failed $62
rejection. Stdlib only, no network, deterministic output.
"""

import os

ENTRY = (
    "SOL $56.40 \u2014 cascading liquidations sweep the $58 support "
    "cluster after the failed $62 rejection."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

# Tournament winner: L2 beat L1/L3/L4/L5 4-0 (see TOURNAMENT.md).
# Hermes' 8 candidates ($161-$188) were disqualified: 2.7-3.1x above the
# verified live spot of $59.95, so none of them can be the 24h low.
