"""Join several text files into one."""

import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    for number in (1, 2, 3):
        (root / f"part{number}.txt").write_text(f"text of part {number}\n")

    with (root / "all.txt").open("w") as merged:
        for path in sorted(root.glob("part*.txt")):
            merged.write(f"--- {path.name} ---\n{path.read_text()}")

    print((root / "all.txt").read_text())
