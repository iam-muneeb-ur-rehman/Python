"""Repeat a function that sometimes fails."""

import time
from functools import wraps


def retry(times, wait=0.01):
    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return function(*args, **kwargs)
                except ConnectionError as error:
                    print(f"attempt {attempt} failed: {error}")
                    if attempt == times:
                        raise
                    time.sleep(wait * attempt)

        return wrapper

    return decorator


failures = iter([True, True, False])


@retry(times=3)
def download():
    if next(failures):
        raise ConnectionError("no network")
    return "file content"


print(download())
