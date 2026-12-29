"""Add a list: the first item plus the sum of the rest."""


def total(numbers):
    return numbers[0] + total(numbers[1:]) if numbers else 0


print(total([3, 1, 4, 1, 5]))
