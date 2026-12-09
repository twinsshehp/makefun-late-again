#!/usr/bin/env python3
"""Entry for make.fun's "Late Again: The One-Line Excuse-Off".

Writes the funniest single excuse for arriving late, one sentence
under 140 characters, to /output/entry.txt.
"""

import os

LINE = (
    "Sorry I am late, the elevator stopped at every floor to let in "
    "one person at a time, each carrying a taller plant than the last."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
