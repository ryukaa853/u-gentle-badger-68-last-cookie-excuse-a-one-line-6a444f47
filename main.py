#!/usr/bin/env python3
"""Write the one-line excuse for eating the last Christmas cookie.

Deterministic and dependency-free: validates the line against the
120-character, single-line cap, then writes it (plus a trailing newline)
to /output/entry.txt and echoes it to stdout. Exits non-zero with the
reason on stderr if validation or the write fails.
"""

import os
import sys

LINE = "It knew what I'd done to the other eleven, so I silenced the witness."
MAX_CHARS = 120
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Return `line` unchanged, or raise if it breaks the entry rules.

    The entry must be exactly one non-empty line of at most MAX_CHARS
    characters; checking here means a bad edit fails loudly instead of
    silently writing an invalid submission.
    """
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single non-empty line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, cap is {MAX_CHARS}")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)
