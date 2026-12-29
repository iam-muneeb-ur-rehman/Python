"""Second largest number in one pass."""


def second_largest(numbers):
    first = second = float("-inf")
    for n in numbers:
        if n > first:
            first, second = n, first
        elif first > n > second:
            second = n
    return second


print(second_largest([12, 45, 7, 45, 23]))
