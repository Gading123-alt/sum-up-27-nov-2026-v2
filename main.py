#!/usr/bin/env python3
"""Entry program for make.fun's "Sum up 27 November's world news in one image".

Deterministic, no network access. Copies the newspaper front-page image
(image.png, in the same directory as this script) to /output/entry.png.
"""

import os
import shutil
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(SCRIPT_DIR, "image.png")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"error: source image not found: {SOURCE}", file=sys.stderr)
        return 1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    destination = os.path.join(OUTPUT_DIR, "entry.png")
    shutil.copyfile(SOURCE, destination)

    # Verify the copy: read the output back and compare byte for byte.
    with open(SOURCE, "rb") as f:
        source_bytes = f.read()
    with open(destination, "rb") as f:
        output_bytes = f.read()
    if not output_bytes:
        print(f"error: output is empty: {destination}", file=sys.stderr)
        return 1
    if output_bytes != source_bytes:
        print(f"error: output differs from source: {destination}", file=sys.stderr)
        return 1
    print(f"wrote {destination} (verified, {len(output_bytes)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
