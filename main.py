"""Cutest Kitten Picture Showdown entry.

Writes the bundled kitten picture to /output/entry.png.

The picture is a tiny cream-and-ginger kitten peeking over the rim of a
giant ceramic teacup, paws gripping the rim, big blue eyes, steam curling
beside its ear, warm golden morning light. It was AI-generated for this
competition and is shipped in this repository as kitten.png, so the entry
needs no network and no secrets at run time.
"""

import os
import shutil
import struct
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kitten.png")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")

MAX_BYTES = 1048576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def read_png_size(path):
    """Return (width, height) from a PNG file using only the stdlib."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("kitten.png is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError("kitten.png has no IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    if not os.path.isfile(SOURCE):
        print("error: kitten.png not found next to main.py", file=sys.stderr)
        return 1
    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        print("error: kitten.png is %d bytes, over the 1 MiB cap" % size,
              file=sys.stderr)
        return 1
    width, height = read_png_size(SOURCE)
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        print("error: kitten.png is %dx%d, over the 1024x1024 cap"
              % (width, height), file=sys.stderr)
        return 1
    os.makedirs(DEST_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    # Verify what actually landed, not just what we meant to copy.
    dest_size = os.path.getsize(DEST)
    dest_width, dest_height = read_png_size(DEST)
    if dest_size != size or (dest_width, dest_height) != (width, height):
        print("error: /output/entry.png does not match kitten.png",
              file=sys.stderr)
        return 1
    print("wrote %s (%dx%d, %d bytes)" % (DEST, width, height, size))
    print("verified %s (%dx%d, %d bytes)"
          % (DEST, dest_width, dest_height, dest_size))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
