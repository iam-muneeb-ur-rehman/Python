"""Cheapest order to multiply a chain of matrices."""

from functools import lru_cache

SIZES = (10, 30, 5, 60)  # matrices 10x30, 30x5 and 5x60


@lru_cache(maxsize=None)
def cost(i, j):
    if j - i == 1:
        return 0
    return min(cost(i, k) + cost(k, j) + SIZES[i] * SIZES[k] * SIZES[j] for k in range(i + 1, j))


print(cost(0, len(SIZES) - 1), "multiplications")
