"""One-line memecoin pitch for DIPWICH, the sandwich coin.

The pitch: every dip is just more filling, and the only exit is lunch.
A coin you hold the way you hold a sandwich — with both hands, and
no intention of putting it down.

Writes the pitch to /output/entry.txt for the make.fun bounty.
"""

import os

LINE = (
    "DIPWICH, the sandwich coin: every dip is just more filling, and "
    "holders agree the only exit is lunch."
)

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def save_line(text: str) -> str:
    """Write the line to the output file and return it."""
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(text)
    return text


if __name__ == "__main__":
    print(save_line(LINE))
