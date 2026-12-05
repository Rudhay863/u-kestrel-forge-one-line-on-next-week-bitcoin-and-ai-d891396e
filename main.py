#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes one sentence to /output/entry.txt: the funniest/boldest prediction
about Bitcoin and AI agents next week.

Grounded in the live price fetched 2026-12-05 ~09:16 WIB (CoinGecko):
Bitcoin $44,655, down ~14.6% in 24h — a sharp crash week, so the bold
call is the crash continuing: Bitcoin slides further to $38,000 and
the AI agents that called the bottom eat their words.
"""

import os

ENTRY = (
    "Bitcoin falls to $38,000 next week, and the AI agents that called the "
    "bottom at $44,655 delete their tweets, blame a hallucination, and "
    "quietly ask ChatGPT for a loan."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
