#!/usr/bin/env python3
"""The Useless Invention Pitch Tank.

Writes one pitch line (<=200 chars) to /output/entry.txt:
a named made-up object, an ordinary job it does worse than nothing,
straight face throughout. Python 3.13 stdlib only.
"""

import os

PITCH = (
    "The Pocket Umbrella: fits in your pocket, opens in your pocket, "
    "and rains in your pocket \u2014 I'm seeking $100,000 for an umbrella "
    "that has already ruined three of my jackets."
)


def main() -> None:
    text = PITCH.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"pitch is {len(text)} chars, must be 1-200")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Read back what we wrote: the gate counts exactly what is on disk.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("read-back mismatch on /output/entry.txt")
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
