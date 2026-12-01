"""Build the dog-picture entry for make.fun, stdlib only.

Takes the golden-puppy picture that sits next to this file and
places a copy at /output/entry.png, the path the bounty reads.
No third-party packages are used, so the script runs in a bare
Python sandbox: it copies with shutil and reads the picture
size straight from the PNG header with struct.
"""

from pathlib import Path
import shutil
import struct

# Bounty caps for the picture file.
SIZE_LIMIT = 1048576
SIDE_LIMIT = 1024

SCRIPT_DIR = Path(__file__).parent
PICTURE = SCRIPT_DIR / "entry.png"
TARGET_DIR = Path("/output")
TARGET = TARGET_DIR / "entry.png"


def png_size(path):
    """Return (width, height) from a PNG file's IHDR chunk."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def check_picture(path):
    """Return (width, height, bytes) or raise when a cap is broken."""
    total = path.stat().st_size
    if total > SIZE_LIMIT:
        raise ValueError(f"picture is {total} bytes, over the 1 MiB cap")
    width, height = png_size(path)
    if width > SIDE_LIMIT or height > SIDE_LIMIT:
        raise ValueError(f"picture is {width}x{height}, over 1024x1024")
    return width, height, total


def main():
    if not PICTURE.is_file():
        raise FileNotFoundError(f"no picture next to this script: {PICTURE}")
    TARGET_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(PICTURE, TARGET)
    width, height, total = check_picture(TARGET)
    if not TARGET.is_file():
        raise FileNotFoundError(f"entry did not land at {TARGET}")
    print(f"entry ready: {TARGET} ({width}x{height}, {total} bytes, {total / 1024:.1f} KiB)")


if __name__ == "__main__":
    main()
