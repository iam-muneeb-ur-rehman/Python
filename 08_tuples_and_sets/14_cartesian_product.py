"""Every combination of two collections."""

from itertools import product

sizes, colours = ("S", "M"), ("black", "white")

for size, colour in product(sizes, colours):
    print(size, colour)
