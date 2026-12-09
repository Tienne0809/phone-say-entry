#!/usr/bin/env python3
"""The funniest thing your phone would say if it could talk.

Writes exactly one line to /output/entry.txt. Deterministic: the same
bytes on every run, no randomness, no network, no input files.
"""

import os

LINE = "You panic when I hit 20%, but you've been running on empty since 2019 and no one's ever plugged you in."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
