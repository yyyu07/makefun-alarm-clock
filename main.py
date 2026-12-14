from pathlib import Path

TEXT = (
    "I did ring — for 47 minutes, through three snoozes and your dream where "
    "I was a fire truck; blaming me now is just your fourth snooze, with paperwork."
)


def main() -> None:
    assert len(TEXT) <= 200, len(TEXT)
    assert "\n" not in TEXT
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
