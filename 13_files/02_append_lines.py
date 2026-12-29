"""Add lines to the end of a file."""

import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "days.txt"
    path.write_text("Monday\n")

    with path.open("a") as file:
        file.write("Tuesday\n")
        file.writelines(["Wednesday\n", "Thursday\n"])

    print(path.read_text())
