"""Handy tools from itertools."""

from itertools import accumulate, chain, count, cycle, islice, repeat, starmap, zip_longest

print(list(islice(count(10, 5), 4)))
print(list(islice(cycle("AB"), 5)))
print(list(repeat("hi", 3)))
print(list(accumulate([1, 2, 3, 4])))
print(list(chain([1, 2], "ab")))
print(list(starmap(pow, [(2, 3), (3, 2)])))
print(list(zip_longest([1, 2, 3], "ab", fillvalue="-")))
