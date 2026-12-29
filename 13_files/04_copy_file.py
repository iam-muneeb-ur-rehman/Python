"""Copy a file by hand and with shutil."""

import shutil
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    source = Path(folder) / "original.txt"
    source.write_text("important data")

    first_copy = source.with_name("copy1.txt")
    first_copy.write_bytes(source.read_bytes())

    second_copy = source.with_name("copy2.txt")
    shutil.copy2(source, second_copy)  # also keeps the timestamps

    print(first_copy.read_text(), "|", second_copy.read_text())
    print(sorted(p.name for p in Path(folder).iterdir()))
