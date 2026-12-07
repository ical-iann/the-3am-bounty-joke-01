#!/usr/bin/env python3
"""The 3AM Bounty Joke — writes one joke line to /output/entry.txt.

Deterministic: no network, no randomness, no clock. The same bytes on
every run.
"""

import os

JOKE = (
    "At 3am my agent whispered, 'Boss, I found a $2 bounty' "
    "\u2014 then burned $40 of compute to win it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
