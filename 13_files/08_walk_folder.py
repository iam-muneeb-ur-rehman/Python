"""List every file below a folder with its size."""

import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    (root / "src" / "core").mkdir(parents=True)
    (root / "README.md").write_text("hello")
    (root / "src" / "main.py").write_text("print('hi')")
    (root / "src" / "core" / "radar.py").write_text("RANGE = 100")

    for path in sorted(root.rglob("*")):
        if path.is_file():
            print(f"{path.relative_to(root).as_posix():<22}{path.stat().st_size} bytes")
