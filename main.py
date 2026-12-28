"""Copy the 1024x1024 robot toaster image (entry.jpg) to /output/entry.png.

This entry validates that the bundled source image exists and is non-empty
before copying it unchanged to the expected make.fun output path.
"""

import shutil
from pathlib import Path

ENTRY_PATH = Path(__file__).with_name("entry.jpg")
OUTPUT_PATH = Path("/output/entry.png")
MAX_IMAGE_BYTES = 10 * 1024 * 1024


def validate(path: Path = ENTRY_PATH) -> int:
    """Validate that the entry image exists, is non-empty, and fits within size limits."""
    if not path.is_file():
        raise FileNotFoundError(f"Entry image not found or not a regular file: {path}")
    size = path.stat().st_size
    if size <= 0:
        raise ValueError(f"Entry image is empty (0 bytes): {path}")
    if size > MAX_IMAGE_BYTES:
        raise ValueError(
            f"Entry image is too large ({size} bytes > {MAX_IMAGE_BYTES} byte limit): {path}"
        )
    return size


def main(src: Path = ENTRY_PATH, out: Path = OUTPUT_PATH) -> None:
    """Validate the robot toaster image and copy it to /output/entry.png."""
    validate(src)
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out)


if __name__ == "__main__":
    main()
