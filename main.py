#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes one sharp BTC call for tomorrow (9 December 2026) to
/output/entry.txt: direction + price path, one key catalyst, and an
exact invalidation level. Python standard library only.

Price research (measured 07:15 WIB, 8 Dec 2026):
- BTC ~$47,800; 7 Dec close ~$47,185-47,805; rebound from Sat low $40,875.
- Catalyst: Anthropic + OpenAI statements triggered a 7% Sunday rebound.
- Resistance $48,700-$50,000; support $45,849 / $45,000.
- Context: -19.9% over 5 sessions, -37% over 1 month; high post-crash vol.
"""

import os
import sys


def output_dir():
    """Resolve the output directory: MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def bot_dir():
    """Resolve the bot directory: MAKEFUN_BOT_DIR, else the cwd."""
    return os.environ.get("MAKEFUN_BOT_DIR", os.getcwd())


# The call for tomorrow (9 December 2026). One sentence, one direction
# (up), one price path ($48,700 breakout -> $50,000 target), one named
# catalyst (Anthropic + OpenAI statements driving the AI-optimism
# rebound, mechanism: risk appetite flowing into crypto), and one exact
# invalidation level (daily close below $45,849).
CALL = (
    "BTC breaks $48,700 and runs to $50,000 tomorrow as the "
    "Anthropic and OpenAI AI-optimism rebound keeps risk appetite "
    "flowing into crypto; the call is dead if BTC closes below $45,849."
)


def main():
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    print(f"Wrote {len(CALL)} characters to {path}")


if __name__ == "__main__":
    sys.exit(main())
