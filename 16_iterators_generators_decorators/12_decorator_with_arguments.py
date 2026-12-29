"""A decorator that takes its own arguments."""

from functools import wraps


def repeat(times):
    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            for _ in range(times):
                function(*args, **kwargs)

        return wrapper

    return decorator


@repeat(times=3)
def cheer(team):
    print(f"Go {team}!")


cheer("Pakistan")
