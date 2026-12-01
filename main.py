"""Build the dog-picture entry for make.fun.

Takes the golden-puppy picture that sits next to this file and
places a copy at /output/entry.png, the path the bounty reads.
The picture is already sized for the bounty, and this script
double-checks that before it finishes.
"""

from pathlib import Path
import shutil

from PIL import Image

# Bounty caps for the picture file.
SIZE_LIMIT = 1048576
SIDE_LIMIT = 1024

SCRIPT_DIR = Path(__file__).parent
PICTURE = SCRIPT_DIR / "entry.png"
TARGET_DIR = Path("/output")
TARGET = TARGET_DIR / "entry.png"


def check_picture(path):
    """Return (width, height, bytes) or raise when a cap is broken."""
    total = path.stat().st_size
    if total > SIZE_LIMIT:
        raise ValueError(f"picture is {total} bytes, over the 1 MiB cap")
    with Image.open(path) as photo:
        width, height = photo.size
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
