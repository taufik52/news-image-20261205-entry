#!/usr/bin/env python3
"""Write the held front-page image to /output/entry.png.

Deterministic: a plain copy, so every run writes the same bytes.
The image itself is rendered by build_frontpage.py in this repo.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)
    print("wrote", DST)


if __name__ == "__main__":
    main()
