#!/usr/bin/env python3
"""Entry program for the make.fun bounty "Sum up 3 December's world news in one image".

Writes the finished image to /output/entry.png.

The image (entry.png) is held in this repository. It was produced by
generate.py (Python + Pillow) from verified news of Thursday 3 December
2026; this program simply copies it to /output/entry.png, which the bounty
brief explicitly allows ("the simplest program copies an image the
repository holds").

Stdlib only, no network, deterministic: a file copy is byte-identical on
every run.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.png"), "/output/entry.png")


if __name__ == "__main__":
    main()
