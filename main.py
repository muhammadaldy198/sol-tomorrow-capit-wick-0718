import os

ENTRY = (
    "SOL closes tomorrow at $58.60: the $53.00 capitulation wick on 1.40M "
    "Kraken volume (6x normal) already flushed forced sellers, and price "
    "reclaimed to $57.55 by the close. Wrong if SOL posts a daily close "
    "below $53.00."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 300  # gate: entry.txt is 1-300 UTF-8 chars
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
