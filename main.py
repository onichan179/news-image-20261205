#!/usr/bin/env python3
"""Entry program for news-image-20261205 (Python 3.13, stdlib only).

The image is drawn by generate.py and bundled in this repository as
entry.png. This program copies those exact bytes to /output/entry.png
after checking the file really is a PNG of 1024x1024 pixels and at most
1 MiB, so the run is deterministic: every run writes identical bytes.
No network, no third-party packages, no arguments.
"""
import hashlib
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")
MAX_BYTES = 1_048_576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_png_size(data):
    """Return (width, height) from a PNG's IHDR chunk, or raise."""
    if len(data) < 24 or data[:8] != PNG_MAGIC:
        raise ValueError("entry.png is not a PNG file")
    length, ctype = struct.unpack(">I4s", data[8:16])
    if ctype != b"IHDR" or length != 13:
        raise ValueError("entry.png has no IHDR chunk where expected")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def check_png_whole(data):
    """Walk the PNG chunks; the file must end with a proper IEND chunk."""
    pos = 8
    while pos + 12 <= len(data):
        length, ctype = struct.unpack(">I4s", data[pos:pos + 8])
        end = pos + 8 + length + 4
        if end > len(data):
            raise ValueError(f"chunk {ctype!r} overruns the file")
        if ctype == b"IEND":
            if end != len(data):
                raise ValueError("trailing bytes after the IEND chunk")
            return
        pos = end
    raise ValueError("entry.png has no IEND chunk")


def main():
    with open(SOURCE, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the "
                         f"{MAX_BYTES} byte limit")
    width, height = read_png_size(data)
    check_png_whole(data)
    if (width, height) != (1024, 1024):
        raise ValueError(f"entry.png is {width}x{height}, expected 1024x1024")
    os.makedirs(DEST_DIR, exist_ok=True)
    with open(DEST, "wb") as fh:
        fh.write(data)
    with open(DEST, "rb") as fh:
        written = fh.read()
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(data).hexdigest():
        raise ValueError("bytes written to /output/entry.png do not match")
    print(f"entry.png: {len(data)} bytes, {width}x{height}, "
          f"sha256 {hashlib.sha256(data).hexdigest()[:16]}...")
    print(f"wrote {DEST}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
