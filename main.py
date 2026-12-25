"""Blame the Robot: The Mince Pie Excuse-Off, one line.

The family robot's excuse for eating the last mince pie on Christmas
morning: it was staging the Santa scene before the kids came down.
Writes the chosen line to /output/entry.txt with no trailing newline.
"""
from pathlib import Path

LINE = (
    "The kids were seconds from finding one untouched pie and no Santa "
    "crumbs, so I ate it to stage the scene; method acting is now in "
    "my firmware."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
