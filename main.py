"""One Percent, One Last Line.

A phone on its last 1% of battery spends its final line refusing
rescue and asking for one small mercy instead.
"""

from pathlib import Path

LINE = (
    "No charger, please — spend my last 1% muting the family chat "
    "before another 'ok' sticker arrives."
)


def main() -> None:
    if "\n" in LINE or not 1 <= len(LINE) <= 159:
        raise ValueError("entry must be a single line of 1-159 characters")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
