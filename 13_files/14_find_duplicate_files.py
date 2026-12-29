"""Find files with identical content by comparing hashes."""

import hashlib
import tempfile
from collections import defaultdict
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    for name, text in {"a.txt": "same", "b.txt": "different", "c.txt": "same"}.items():
        (root / name).write_text(text)

    groups = defaultdict(list)
    for path in sorted(root.iterdir()):
        groups[hashlib.sha256(path.read_bytes()).hexdigest()].append(path.name)

    for names in groups.values():
        if len(names) > 1:
            print("Duplicates:", names)
