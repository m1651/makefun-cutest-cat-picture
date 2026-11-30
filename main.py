#!/usr/bin/env python3
"""Cutest Cat Picture Showdown — entry program.

Writes the bundled AI-generated cat picture to /output/entry.png.

The picture ships in this repository as entry.png (a whole PNG, at most
1 MiB and at most 1024x1024 pixels). This program validates those gate
conditions with the standard library only, then copies the image bytes
unchanged to the output path. No network access, no third-party code.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def read_png_dimensions(path):
    """Return (width, height) parsed from the PNG IHDR chunk, stdlib only."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != PNG_SIGNATURE:
        fail("bundled image is not a PNG file")
    if header[12:16] != b"IHDR":
        fail("bundled PNG has no IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    output = os.path.join(output_dir, "entry.png")

    if not os.path.isfile(source):
        fail(f"bundled image not found: {source}")

    size = os.path.getsize(source)
    if size == 0:
        fail("bundled image is empty")
    if size > MAX_BYTES:
        fail(f"bundled image is {size} bytes, over the 1 MiB gate")

    width, height = read_png_dimensions(source)
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        fail(f"bundled image is {width}x{height}, over the 1024x1024 gate")
    if width == 0 or height == 0:
        fail("bundled image has a zero dimension")

    os.makedirs(output_dir, exist_ok=True)
    shutil.copyfile(source, output)

    written = os.path.getsize(output)
    if written != size:
        fail(f"output size {written} does not match source size {size}")

    # Re-read the output and confirm it is still the same whole PNG we
    # validated, so a partial or truncated copy can never pass silently.
    with open(output, "rb") as handle:
        copied = handle.read()
    if len(copied) != size or copied[:8] != PNG_SIGNATURE:
        fail("output failed re-validation after copy")
    out_width, out_height = read_png_dimensions(output)
    if (out_width, out_height) != (width, height):
        fail("output dimensions changed after copy")

    print(f"wrote {output} ({written} bytes, {width}x{height} PNG)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
