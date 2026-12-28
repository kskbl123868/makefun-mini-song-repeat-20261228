"""Write the one-line entry for the make.fun song-on-repeat bounty."""

from pathlib import Path

LINE = (
    'Robyn, "Dancing On My Own" — 2 a.m., headphones on: "I\'m in the '
    'corner, watching you kiss her," still dancing, because that synth '
    "pulse lets heartbreak move instead of sit still — so I loop it."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200, len(LINE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
