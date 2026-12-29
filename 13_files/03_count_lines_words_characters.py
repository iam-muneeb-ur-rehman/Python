"""Count lines, words and characters, like the wc command."""

import tempfile
from pathlib import Path


def count(path):
    text = path.read_text(encoding="utf-8")
    return len(text.splitlines()), len(text.split()), len(text)


with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "text.txt"
    path.write_text("Python makes files easy.\nThis is line two.\n", encoding="utf-8")
    print("lines={}, words={}, characters={}".format(*count(path)))
