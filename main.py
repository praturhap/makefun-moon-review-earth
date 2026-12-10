"""One Line: The Moon's Review of Earth. Writes the entry to /output/entry.txt."""

import os

LINE = (
    "Four billion years pulling your tides, and your only visit was a flag, "
    "some golf balls and bags of poop. Four stars. Come back."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
