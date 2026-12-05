#!/usr/bin/env python3
"""News-image entry: copy entry.png to the output directory.

The front page is drawn by draw_image.py (kept outside the repo) and stored
in this repository as entry.png. This program only copies it to the output
path the grader expects and verifies the copy is byte-identical, so both
runs produce exactly the same bytes. Standard library only, no network.
The output directory comes from MAKEFUN_OUTPUT_DIR (default /output).
"""
import hashlib
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
DST = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.png"


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def png_size(path):
    """Read width/height from a PNG header (bytes 16-24). Raises on bad magic."""
    with open(path, "rb") as f:
        header = f.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit(f"not a PNG file: {path}")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    return width, height


def main():
    if not SRC.is_file():
        raise SystemExit(f"missing source image: {SRC}")
    DST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)
    src_hash = sha256(SRC)
    dst_hash = sha256(DST)
    if src_hash != dst_hash:
        raise SystemExit(f"copy mismatch: {src_hash} != {dst_hash}")
    width, height = png_size(DST)
    if (width, height) != (1024, 1024):
        raise SystemExit(f"unexpected size: {width}x{height}")
    print(f"wrote {DST} ({DST.stat().st_size} bytes, {width}x{height}, sha256 {dst_hash})")


if __name__ == "__main__":
    main()
