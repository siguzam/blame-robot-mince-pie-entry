#!/usr/bin/env python3
"""Blame the Robot: The Mince Pie Excuse-Off.

One funny line blaming the robot, at most 160 characters, exactly one
line. The line lives in entry.txt beside this file. This program
validates it (single line, length cap, non-empty) and copies it byte
for byte to /output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt
when that is set for local tests. Stdlib only.
"""

import os
import shutil
import sys

MAX_CHARS = 160


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")
    try:
        with open(src, "r", encoding="utf-8") as fh:
            text = fh.read()
    except FileNotFoundError:
        print("error: entry.txt is missing", file=sys.stderr)
        return 1
    line = text.strip()
    if not line:
        raise ValueError("entry.txt is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError("entry is %d chars, cap is %d" % (len(line), MAX_CHARS))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    shutil.copyfile(src, dst)
    print("wrote %s (%d chars)" % (dst, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
