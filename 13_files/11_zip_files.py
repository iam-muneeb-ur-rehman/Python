"""Create a zip archive, list it and extract it."""

import tempfile
import zipfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    for name in ("a.txt", "b.txt"):
        (root / name).write_text(f"content of {name}\n" * 50)

    archive = root / "backup.zip"
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as bundle:
        for path in sorted(root.glob("*.txt")):
            bundle.write(path, path.name)

    with zipfile.ZipFile(archive) as bundle:
        for info in bundle.infolist():
            print(f"{info.filename}: {info.file_size} -> {info.compress_size} bytes")
        bundle.extractall(root / "restored")

    print("Restored:", sorted(p.name for p in (root / "restored").iterdir()))
