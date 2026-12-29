"""Print the lines of a log that contain a word."""

import tempfile
from pathlib import Path

LOG = """10:01 INFO engine started
10:02 ERROR brake message missing
10:03 INFO speed 40
10:04 ERROR unknown message id
"""

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "car.log"
    path.write_text(LOG)

    with path.open() as file:
        for number, line in enumerate(file, start=1):
            if "ERROR" in line:
                print(f"line {number}: {line.strip()}")
