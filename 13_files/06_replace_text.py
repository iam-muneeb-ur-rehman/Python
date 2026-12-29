"""Replace text inside a file."""

import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "settings.txt"
    path.write_text("host=localhost\nport=8080\n")

    path.write_text(path.read_text().replace("8080", "9090"))
    print(path.read_text())
