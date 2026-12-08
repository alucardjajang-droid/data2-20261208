#!/usr/bin/env python3
"""Copy text.txt to /output/entry.txt for the data2 one-liner entry.

Stdlib only. Resolves the output directory as MAKEFUN_OUTPUT_DIR, then
/output, then the script directory.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "text.txt")

    # Prefer the grader-provided output dir, fall back to /output, then
    # to the script directory when neither exists (local runs).
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = here
    dst = os.path.join(out_dir, "entry.txt")

    with open(src, "r", encoding="utf-8") as f:
        text = f.read()
    if not text.strip():
        print("error: text.txt is empty", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    try:
        shutil.copyfile(src, dst)
    except shutil.SameFileError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
