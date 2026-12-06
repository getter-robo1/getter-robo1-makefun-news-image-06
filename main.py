"""Copy the bundled entry.png to the grader output directory.

The entry image is drawn at build time and shipped in this repository as
entry.png; this program only copies it, byte for byte, to the output
directory the grader provides.

Python 3.13 standard library only: os, shutil, sys. Deterministic: the
output is always an exact copy of the bundled entry.png.
"""
import os
import shutil
import sys


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        sys.stderr.write("entry.png not found next to main.py\n")
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
