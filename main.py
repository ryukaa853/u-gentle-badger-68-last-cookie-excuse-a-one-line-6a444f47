#!/usr/bin/env python3
"""Write the one-line excuse for eating the last Christmas cookie."""

import os

LINE = "It knew what I'd done to the other eleven, so I silenced the witness."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
