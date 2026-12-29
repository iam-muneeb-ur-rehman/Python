"""Indexes of two numbers that add up to a target."""


def two_sum(numbers, target):
    seen = {}
    for i, n in enumerate(numbers):
        if target - n in seen:
            return seen[target - n], i
        seen[n] = i
    return None


print(two_sum([2, 7, 11, 15], 26))
print(two_sum([1, 2, 3], 10))
