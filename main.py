"""Alarm Clock's Funniest Excuse — R1 entry.

Writes the one-line excuse to /output/entry.txt, no trailing newline.
"""

import os

ENTRY = "I rang at 6. You mumbled 'five more minutes' in your sleep \u2014 and I believed you."
# The clock's excuse: it rang, the owner sleep-mumbled, and the clock took
# the sleeper at their word. Gullible clock, first-read twist, 80 chars.

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
