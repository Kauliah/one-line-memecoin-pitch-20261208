#!/usr/bin/env python3
"""RentDue: a memecoin pitched in one line.

The entry writes a single sentence to /output/entry.txt: the name of an
invented memecoin and its pitch, delivered with a completely straight face.
"""

import os

PITCH = "RentDue is a stablecoin pegged to your landlord's patience."


def main() -> None:
    text = PITCH.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError(f"pitch must be 1-160 chars, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
