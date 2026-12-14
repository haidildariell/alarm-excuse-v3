#!/usr/bin/env python3
"""The Pillow Bribed Me - one-line alarm clock excuse for make.fun.

Writes one funny line, in the alarm clock's own voice, to the grader
output directory. Output-first: the primary write goes to
MAKEFUN_OUTPUT_DIR (or /output); any local copy is best-effort inside
try/except so a read-only repo can never fail the run.
"""

import os

SETUP = "Your pillow bribed me at 3:17 A.M. with one warm ear and a fresh dream"
BEAT = "I took it, turned my face to the wall"
REVERSAL = "and let my snooze button keep the receipt."


def compose_line():
    line = SETUP + "; " + BEAT + ", " + REVERSAL
    if "\n" in line or not 1 <= len(line) <= 200:
        raise ValueError("entry line outside the one-line 200 character gate")
    return line


LINE = compose_line()


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    return path


def main():
    write_entry()
    try:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod(local, 0o644)
    except OSError:
        pass
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
