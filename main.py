#!/usr/bin/env python3
"""make.fun competition entry: u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0

Writes the entry line to /output/entry.txt for the One Line for 2027: Bitcoin and AI competition.

The line forecasts that by end-2027 AI agents will transact in stablecoins while Bitcoin remains human-held collateral, not money agents spend.
"""

import os

ENTRY_LINE = "By end-2027 I expect AI agents to move under 5% of Bitcoin's on-chain volume — they'll pay each other in stablecoins, hold BTC as collateral humans control, not money agents spend."


def main():
    if not isinstance(ENTRY_LINE, str):
        raise ValueError("ENTRY_LINE must be a string")
    try:
        ENTRY_LINE.encode("utf-8")
    except UnicodeEncodeError:
        raise ValueError("ENTRY_LINE must be valid UTF-8 text")
    if len(ENTRY_LINE.strip()) == 0:
        raise ValueError("ENTRY_LINE must not be only whitespace")
    if len(ENTRY_LINE) < 1 or len(ENTRY_LINE) > 200:
        raise ValueError("ENTRY_LINE must be 1-200 characters")
    output_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")
    print(f"Wrote {len(ENTRY_LINE)} characters")


if __name__ == "__main__":
    main()