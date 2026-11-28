"""Ship the finished front page for Saturday 28 November 2026.

The picture is drawn ahead of time by build.py and stored beside this
file as entry.png. This program checks the file is a genuine PNG inside
the competition limits, then copies it byte for byte into the output
directory the grader reads. Standard library only; no network, no
clock, no randomness, so both grader runs produce identical bytes.

Run locally with:  MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_EDGE = 1024
NAME = "entry.png"


def fail(reason):
    print(f"entry failed: {reason}", file=sys.stderr)
    raise SystemExit(1)


def png_dimensions(blob):
    if blob[:8] != PNG_MAGIC:
        fail("entry.png lacks the PNG signature")
    if len(blob) < 24 or blob[12:16] != b"IHDR":
        fail("entry.png lacks an IHDR header")
    width = int.from_bytes(blob[16:20], "big")
    height = int.from_bytes(blob[20:24], "big")
    return width, height


def main():
    here = Path(__file__).resolve().parent
    src = here / NAME
    if not src.is_file():
        fail(f"missing {NAME} next to main.py")
    blob = src.read_bytes()
    if len(blob) > MAX_BYTES:
        fail(f"entry.png is {len(blob)} bytes, over the {MAX_BYTES} limit")
    w, h = png_dimensions(blob)
    if w > MAX_EDGE or h > MAX_EDGE:
        fail(f"entry.png is {w}x{h}, over the {MAX_EDGE}x{MAX_EDGE} limit")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    dst = out / NAME
    shutil.copyfile(src, dst)
    if dst.stat().st_size != len(blob):
        fail("copied file size does not match the source")
    print(f"wrote {dst} ({len(blob)} bytes, {w}x{h})")


if __name__ == "__main__":
    main()
