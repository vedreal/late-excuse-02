#!/usr/bin/env python3
"""Entry for make.fun: Funniest One-Line Excuse for Being Late.

Writes the funniest one-line excuse for being late, in 200 characters or
less: unexpected, tight, and worth repeating to a friend. The line is the
winner of 7 candidates scored against the judge rubric in CANDIDATES.md
(24/25): the elevator that took the narrator hostage and made them listen
to its hold music.
"""

import os

LINE = "I was on time, then my elevator held me hostage between floors and made me listen to its hold music."


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters, not
    # only whitespace. Fail loudly here rather than shipping an invalid entry.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
