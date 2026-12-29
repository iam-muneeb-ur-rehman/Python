"""Find out where an error happened."""

import traceback


def inner():
    return 1 / 0


def outer():
    return inner()


try:
    outer()
except ZeroDivisionError as error:
    for frame in traceback.extract_tb(error.__traceback__):
        print(f"line {frame.lineno} in {frame.name}: {frame.line}")
    print("Error:", error)
