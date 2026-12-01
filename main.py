"""Cutest Dog Picture Showdown - entry builder.

Copies the prepared AI-generated cute golden puppy picture
(entry.png, in the same folder as this script) to /output/entry.png
for the make.fun $2 bounty submission.
"""
import os
import shutil
from pathlib import Path

from PIL import Image

MAX_BYTES = 1 * 1024 * 1024  # 1 MiB
MAX_DIM = 1024

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
OUT_DIR = Path("/output")
OUT = OUT_DIR / "entry.png"


def main():
    if not SRC.exists():
        raise FileNotFoundError(f"Source image not found: {SRC}")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    size = OUT.stat().st_size
    print(f"Wrote {OUT} ({size} bytes, {size / 1024:.1f} KiB)")
    # Validation: output must exist, be <= 1 MiB, and <= 1024x1024.
    if not OUT.exists():
        raise FileNotFoundError(f"Output image missing: {OUT}")
    if size > MAX_BYTES:
        raise ValueError(f"Output too large: {size} bytes > {MAX_BYTES} bytes (1 MiB)")
    with Image.open(OUT) as im:
        width, height = im.size
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError(f"Output too big: {width}x{height} > {MAX_DIM}x{MAX_DIM}")
    print(f"Checked OK: {width}x{height}, {size} bytes <= 1 MiB")


if __name__ == "__main__":
    main()
