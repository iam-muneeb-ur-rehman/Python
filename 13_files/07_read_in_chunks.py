"""Read a large file piece by piece to save memory."""

import tempfile
from pathlib import Path


def chunks(path, size):
    with open(path, "rb") as file:
        while chunk := file.read(size):
            yield chunk


with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "big.bin"
    path.write_bytes(b"x" * 2500)

    for number, chunk in enumerate(chunks(path, 1024), start=1):
        print(f"chunk {number}: {len(chunk)} bytes")
