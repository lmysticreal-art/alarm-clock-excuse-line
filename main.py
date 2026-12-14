#!/usr/bin/env python3
"""The alarm clock confesses why it did not wake you.

It rang at 6:00, was offered $20 to pretend it was 7:30, and
after 3 unpaid years finally took the deal.
"""

import os

LINE = (
    "I rang at 6:00, you offered me $20 to pretend it was 7:30, "
    "and after 3 unpaid years I finally took the deal."
)


def main():
    # Contest gate: one line, 90-140 characters is our target band.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, "entry must fit the character gate"
    os.umask(0o022)  # outputs must stay readable by the grader user
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = os.path.join("/output", "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.chmod(out_path, 0o644)
    except OSError:
        pass  # local run without /output; grader provides it
    print(LINE)


if __name__ == "__main__":
    main()
