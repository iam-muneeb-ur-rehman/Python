"""Assertions catch programming mistakes early."""


def average(numbers):
    assert numbers, "average() needs at least one number"
    return sum(numbers) / len(numbers)


print(average([2, 4, 9]))
try:
    average([])
except AssertionError as error:
    print("AssertionError:", error)
