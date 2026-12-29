"""Rename many files at once."""

import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as name:
    folder = Path(name)
    for original in ("IMG_3.jpg", "IMG_1.jpg", "IMG_2.jpg"):
        (folder / original).touch()

    for number, path in enumerate(sorted(folder.glob("*.jpg")), start=1):
        path.rename(folder / f"hunza_{number:02}.jpg")

    print(sorted(p.name for p in folder.iterdir()))
