"""Ignore one expected error with contextlib.suppress."""

from contextlib import suppress
from pathlib import Path

with suppress(FileNotFoundError):
    Path("this-file-does-not-exist.tmp").unlink()
    print("file deleted")

print("the program continues")
