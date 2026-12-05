#!/usr/bin/env python3
"""news-image-20261205 entrypoint.

Copies the front-page image this repository holds (entry.png) byte-for-byte
to /output/entry.png. Standard library only, no network, deterministic.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    if not os.path.isfile(SOURCE):
        print(f"missing source image: {SOURCE}", file=sys.stderr)
        return 1
    size = os.path.getsize(SOURCE)
    if size > 1048576:
        print(f"source image too large: {size} bytes", file=sys.stderr)
        return 1
    dest = os.path.join(out_dir, "entry.png")
    with open(SOURCE, "rb") as src, open(dest, "wb") as dst:
        shutil.copyfileobj(src, dst)
    # verify the copy landed whole: same byte count as the source
    if os.path.getsize(dest) != size:
        print("copy incomplete", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
