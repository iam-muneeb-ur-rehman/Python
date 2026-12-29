"""Write a text file and read it back."""

import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "notes.txt"

    with open(path, "w", encoding="utf-8") as file:
        file.write("first line\n")
        file.write("second line\n")

    with open(path, encoding="utf-8") as file:
        for number, line in enumerate(file, start=1):
            print(number, line.rstrip())
