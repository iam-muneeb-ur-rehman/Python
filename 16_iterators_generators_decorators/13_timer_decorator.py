"""Measure how long a function takes."""

import time
from functools import wraps


def timed(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = function(*args, **kwargs)
        print(f"{function.__name__} took {time.perf_counter() - start:.3f} s")
        return result

    return wrapper


@timed
def add_up(limit):
    return sum(range(limit))


print(add_up(1_000_000))
