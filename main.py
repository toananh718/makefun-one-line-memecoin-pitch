"""One-line memecoin pitch for DIPWICH, the sandwich coin.

The pitch: every dip is just more filling, and the only exit is lunch.
A coin you hold the way you hold a sandwich — with both hands, and
no intention of putting it down.

Writes the pitch to /output/entry.txt for the make.fun bounty. The bounty
gate takes 1-160 characters, so the pitch is validated before it is
written: ASCII only, one line, inside the gate.
"""

from pathlib import Path

LINE = (
    "DIPWICH, the sandwich coin: every dip is just more filling, and "
    "holders agree the only exit is lunch."
)

MAX_CHARS = 160
OUT_FILE = Path("/output/entry.txt")


def check_line(text: str) -> None:
    """Refuse a line the bounty gate would reject."""
    if not text or text.strip() != text or "\n" in text:
        raise ValueError("entry must be one non-empty line")
    if not text.isascii():
        raise ValueError("entry must be plain ASCII")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows {MAX_CHARS}")


def save_line(text: str) -> Path:
    """Validate the line, write it to the output file, return the path."""
    check_line(text)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(text, encoding="utf-8")
    return OUT_FILE


def main() -> None:
    save_line(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
