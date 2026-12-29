"""Recognise a file type by its first bytes."""

import tempfile
from pathlib import Path

SIGNATURES = {b"\x89PNG": "PNG image", b"%PDF": "PDF document", b"PK\x03\x04": "ZIP archive"}


def file_type(data):
    for start, name in SIGNATURES.items():
        if data.startswith(start):
            return name
    return "unknown"


with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "picture"
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + bytes(8))
    data = path.read_bytes()
    print(data[:8].hex(" "), "->", file_type(data))

print(file_type(b"%PDF-1.7"), "|", file_type(b"hello"))
