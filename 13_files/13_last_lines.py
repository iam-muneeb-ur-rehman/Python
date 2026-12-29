"""Show the last lines of a file, like the tail command."""

import tempfile
from collections import deque
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "numbers.txt"
    path.write_text("".join(f"line {n}\n" for n in range(1, 101)))

    with path.open() as file:
        for line in deque(file, maxlen=3):
            print(line, end="")
