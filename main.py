"""Noodle Lasso Catches the Shrimp and Egg.

Writes the finished square illustration to the grader output path.
The picture shows a focused octopus chef in a busy ramen kitchen
whose flying noodle loop catches a shrimp and a halved egg mid-air
above a steaming bowl, while its other arms keep the counter moving.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSET = HERE / "entry.jpg"


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.png"
    return Path("/output/entry.png")


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    data = ASSET.read_bytes()
    if not data:
        raise ValueError("entry image is empty")
    if len(data) > 1024 * 1024:
        raise ValueError("entry image exceeds 1 MiB")
    target.write_bytes(data)


if __name__ == "__main__":
    main()
