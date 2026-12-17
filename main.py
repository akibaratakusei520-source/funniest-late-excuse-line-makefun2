"""The funniest one-line excuse for being late to work."""

import os

LINE = (
    "Sorry I'm late: my houseplant staged an intervention about my snooze "
    "button, and honestly, it had receipts."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
