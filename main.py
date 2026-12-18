"""The Funniest Excuse for Missing a Meeting — revision 1 of five,
weakest first, champion last.

Writes the line to entry.txt under MAKEFUN_OUTPUT_DIR (default
/output) and prints it.
"""

import os

LINE = (
    "I joined a different meeting, took excellent notes, and only "
    "realized during their birthday announcements."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
