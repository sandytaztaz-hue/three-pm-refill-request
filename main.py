"""Writes one 3 PM text from an empty coffee mug to its owner."""

import os

TEXT = (
    "hi, it's 3pm. you're yawning at your spreadsheet, i've been "
    "empty since 11, and you watered the plant TWICE. please refill "
    "your actual desk partner?"
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)
        print(TEXT)


if __name__ == "__main__":
    main()
