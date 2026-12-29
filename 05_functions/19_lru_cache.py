"""Cache results with functools.lru_cache."""

from functools import lru_cache


@lru_cache(maxsize=None)
def ways(steps):
    """Ways to climb the steps taking 1, 2 or 3 at a time."""
    if steps < 0:
        return 0
    if steps == 0:
        return 1
    return ways(steps - 1) + ways(steps - 2) + ways(steps - 3)


print(ways(30))
print(ways.cache_info())
