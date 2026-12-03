#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest -- entry program.

Writes a single funny excuse for being late to work to /output/entry.txt.
Gate: UTF-8 text, 1-120 characters, not only whitespace.
"""

import os

ENTRY = "Sorry I'm late \u2014 a pigeon stole my badge off the lanyard, flew it to the roof, and I ransomed it back with a croissant."

def main():
    # Gate: 1-120 chars, single line, not only whitespace (119 chars).
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
