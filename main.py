#!/usr/bin/env python3
"""Outsourced to Wool - one-line alarm excuse."""
import os

SCENE = "At 6:10 you threw me into the laundry basket; "
BEAT = "I buzzed face-down in a sock until 7:45, "
REVERSAL = (
    "which means you didn't miss my alarm, Gary, "
    "you just outsourced it to wool."
)
LINE = SCENE + BEAT + REVERSAL


def main():
    assert "\n" not in LINE
    assert len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    # Local copy is best-effort only; a read-only repo must not fail the run.
    try:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.chmod(local, 0o644)
    except OSError:
        pass
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
