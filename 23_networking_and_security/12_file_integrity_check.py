"""Notice changed files by comparing hashes."""

import hashlib
import tempfile
from pathlib import Path


def snapshot(folder):
    return {path.name: hashlib.sha256(path.read_bytes()).hexdigest() for path in folder.iterdir()}


with tempfile.TemporaryDirectory() as name:
    folder = Path(name)
    (folder / "config.txt").write_text("mode=safe")
    (folder / "data.txt").write_text("1,2,3")
    before = snapshot(folder)

    (folder / "config.txt").write_text("mode=debug")
    (folder / "new.txt").write_text("?")
    after = snapshot(folder)

for name in sorted(after):
    if name not in before:
        print("new file:", name)
    elif before[name] != after[name]:
        print("changed: ", name)
