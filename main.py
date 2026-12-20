"""The Funniest Excuse for Missing a Meeting — revision 6,
final-window orthogonal draft.

The round-2 line (filed under already attended) landed screened at
53.36%, so this revision switches to the wrong-meeting cluster:
update delivered to Finance, applause received. Dual-judge
prescreen tied 2-2, control pair passing 4-0; weak incumbent,
final window, submit.

Writes the line to entry.txt under MAKEFUN_OUTPUT_DIR (default
/output) and prints it.
"""

import os

LINE = (
    "I joined the wrong meeting, gave my update to Finance, and "
    "they applauded — I couldn't attend ours twice in one morning."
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
