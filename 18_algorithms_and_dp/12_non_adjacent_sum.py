"""Largest sum without taking two neighbours."""


def best_sum(numbers):
    take, skip = 0, 0
    for n in numbers:
        take, skip = skip + n, max(skip, take)
    return max(take, skip)


print(best_sum([2, 7, 9, 3, 1]), best_sum([5, 1, 1, 5]))
