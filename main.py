#!/usr/bin/env python3
"""The Cat Clearly Did Not Knock Over That Mug.

Writes the finished 1024x1024 artwork to /output/entry.png, the path the
make.fun program harness grades. The picture itself lives beside this file
as artwork.png: an orange tabby sitting primly on a kitchen table, staring
at the camera with enormous innocent eyes, one paw still raised with a
coffee drip on it, next to a toppled red mug, a steaming coffee spill and
a trail of coffee paw prints. The evidence is overwhelming; the cat is
unbothered.
"""

import os
import shutil
import sys


def output_path() -> str:
    """Where the graded image goes, with a local fallback for manual runs."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return os.path.join(override, "entry.png")
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.png"
    return os.path.join(os.getcwd(), "output", "entry.png")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "artwork.png")
    if not os.path.isfile(source):
        print(f"missing artwork: {source}", file=sys.stderr)
        return 1

    destination = output_path()
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({os.path.getsize(destination)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
