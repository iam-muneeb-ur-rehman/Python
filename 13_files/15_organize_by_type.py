"""Move files into folders by extension."""

import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    for name in ("cv.pdf", "photo.jpg", "notes.txt", "plan.pdf"):
        (root / name).touch()

    for path in [p for p in root.iterdir() if p.is_file()]:
        target = root / path.suffix[1:]
        target.mkdir(exist_ok=True)
        path.rename(target / path.name)

    for path in sorted(root.rglob("*.*")):
        print(path.relative_to(root).as_posix())
