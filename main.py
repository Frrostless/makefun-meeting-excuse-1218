"""The Funniest Excuse for Missing a Meeting — revision 5 of five,
weakest first, champion last; this revision is the champion.

Writes the line to entry.txt under MAKEFUN_OUTPUT_DIR (default
/output) and prints it.
"""

import os

LINE = (
    "I rehearsed my update so thoroughly that my brain filed the "
    'meeting under "already attended."'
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
