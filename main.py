#!/usr/bin/env python3
"""Write a one-line excuse for being late to /output/entry.txt."""

import os

LINE = "Sorry, I'm 10 minutes late: my toddler hid one shoe in the washing machine and is negotiating its release for two biscuits."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        try:
            os.makedirs("output", exist_ok=True)
            with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
        except OSError:
            with open("entry.txt", "w", encoding="utf-8") as f:
                f.write(LINE + "\n")


if __name__ == "__main__":
    main()
