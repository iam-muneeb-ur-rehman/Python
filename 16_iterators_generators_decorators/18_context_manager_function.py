"""A context manager written as a generator."""

import os
import tempfile
from contextlib import contextmanager


@contextmanager
def inside(folder):
    previous = os.getcwd()
    os.chdir(folder)
    try:
        yield folder
    finally:
        os.chdir(previous)


before = os.getcwd()
with tempfile.TemporaryDirectory() as folder, inside(folder):
    print("moved:", os.getcwd() != before)
print("back: ", os.getcwd() == before)
