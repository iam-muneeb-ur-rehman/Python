"""Cache a result for a limited time."""

import time
from functools import wraps


def cache_for(seconds):
    def decorator(function):
        stored = {}

        @wraps(function)
        def wrapper(*args):
            now = time.monotonic()
            if args not in stored or now - stored[args][0] > seconds:
                stored[args] = (now, function(*args))
            return stored[args][1]

        return wrapper

    return decorator


@cache_for(seconds=0.1)
def read_temperature(room):
    print("  reading the sensor in", room)
    return 22.5


read_temperature("lab")
read_temperature("lab")  # answered from the cache
time.sleep(0.15)
print(read_temperature("lab"))
