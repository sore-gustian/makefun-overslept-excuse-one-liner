"""The Funniest Excuse You Overslept With.

Reframe oversleeping as accidental time travel: the excuse sounds
grand, and the rough landing admits everything else.
"""

import os

LINE = (
    "I did not oversleep. I time-traveled forward five hours "
    "and the landing was rough."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
