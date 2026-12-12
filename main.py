#!/usr/bin/env python3
"""Write one entry for "The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping" to /output/entry.txt.

The entry is "Blinking Into Early Retirement": plain UTF-8 text under the 200-character
competition cap, no trailing newline. Python 3, standard library only,
no network.
"""

import os

ENTRY = "I didn't drop — I saw 47 devices, one microwave flirting on my frequency, and your 3 a.m. update, so I blinked twice and chose early retirement."


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
