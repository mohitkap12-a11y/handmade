#!/usr/bin/env python3
"""Shuffle screenshots so a reviewer can't tell whose is whose.

    python3 blind.py ours.png linear.png things.png --out .handmade/page/round-1

Copies the pictures to OUT/A.png, B.png, … in random order and writes which is which to
OUT-key.json, beside the folder and not in it. Give the reviewer the folder only. Standard library.
"""
import argparse
import json
import os
import secrets
import shutil
import sys


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pictures", nargs="+", help="screenshots taken at the same width")
    ap.add_argument("--out", required=True, help="a new folder")
    a = ap.parse_args()
    missing = [p for p in a.pictures if not os.path.isfile(p)]
    if missing:
        print(f"error: not found: {', '.join(missing)}", file=sys.stderr)
        return 2
    if len(a.pictures) > 26:
        print("error: 26 pictures at most", file=sys.stderr)
        return 2
    out = a.out.rstrip("/\\")
    if os.path.isdir(out) and os.listdir(out):
        print(f"error: {out} already has files. Use a new folder for each round.", file=sys.stderr)
        return 2
    os.makedirs(out, exist_ok=True)
    order = list(a.pictures)
    secrets.SystemRandom().shuffle(order)
    key = {}
    for i, p in enumerate(order):
        name = chr(65 + i) + os.path.splitext(p)[1].lower()
        shutil.copyfile(p, os.path.join(out, name))
        key[name] = os.path.abspath(p)
    with open(out + "-key.json", "w", encoding="utf-8") as f:
        json.dump(key, f, indent=2)
    print(f"{len(order)} pictures in {out}. The key is in {out}-key.json: keep it from the reviewer.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
