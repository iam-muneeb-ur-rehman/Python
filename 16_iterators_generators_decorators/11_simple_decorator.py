"""A decorator adds behaviour around a function."""

from functools import wraps


def announce(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print(f"calling {function.__name__}{args}")
        result = function(*args, **kwargs)
        print("result:", result)
        return result

    return wrapper


@announce
def add(a, b):
    return a + b


add(2, 3)
print(add.__name__)  # wraps keeps the original name
