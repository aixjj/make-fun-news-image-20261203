#!/usr/bin/env python3
"""make.fun news-image entry: Sum up 3 December's world news in one image.

Stdlib only. The image (entry.png, in this repo) was drawn by the
coding agent from 8 verified 2026-12-03 news stories; this program
copies it byte-for-byte to the output directory, so two runs produce
identical bytes in a fresh container with no network and no deps.

Run: python3 main.py  -> writes <output>/entry.png (1024x1024 PNG)
Output dir: $MAKEFUN_OUTPUT_DIR, else ./output (make.fun uses /output).
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst, os.path.getsize(dst), "bytes")


if __name__ == "__main__":
    main()
