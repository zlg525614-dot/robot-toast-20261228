"""Copy the 1024x1024 robot toaster image (entry.jpg) to /output/entry.png."""

import shutil
from pathlib import Path


def main() -> None:
    src = Path(__file__).with_name("entry.jpg")
    out = Path("/output/entry.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out)


if __name__ == "__main__":
    main()
