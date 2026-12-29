"""Alarm clock strike one line, 116 of 280 characters (make.fun entry)."""

import os

ENTRY = "I woke you at 6:40 for your 7:15 train 61 times, and you still told Priya your phone gets you up, so ask your phone."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
