"""Flatten a list of lists by one level."""

from itertools import chain

nested = [[1, 2], [3], [4, 5, 6]]

print([x for row in nested for x in row])
print(list(chain.from_iterable(nested)))
