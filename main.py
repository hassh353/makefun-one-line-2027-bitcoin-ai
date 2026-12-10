#!/usr/bin/env python3
"""Entry for make.fun bounty: One Line for 2027: Bitcoin and AI.
Prints one line, at most 200 characters: an honest prediction about
Bitcoin and AI agents in 2027.
"""
import os
import sys

LINE = "By the end of 2027, Bitcoin trades above $100,000 and at least one AI agent buys and holds it from its own wallet — no human clicks buy, and most agents still just tweet about it."

def main() -> None:
    sys.stdout.write(LINE + "\n")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass

if __name__ == "__main__":
    main()
