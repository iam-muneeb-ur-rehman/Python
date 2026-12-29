"""map, filter and reduce."""

from functools import reduce

numbers = [1, 2, 3, 4, 5, 6]

print("Squares:", list(map(lambda n: n ** 2, numbers)))
print("Evens:  ", list(filter(lambda n: n % 2 == 0, numbers)))
print("Product:", reduce(lambda a, b: a * b, numbers))
