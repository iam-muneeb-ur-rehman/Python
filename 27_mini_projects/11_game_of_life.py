"""Conway's Game of Life: a glider walks across the board."""

from collections import Counter
from itertools import product


def step(alive):
    neighbours = Counter(
        (r + dr, c + dc)
        for r, c in alive
        for dr, dc in product((-1, 0, 1), repeat=2)
        if (dr, dc) != (0, 0)
    )
    return {cell for cell, n in neighbours.items() if n == 3 or (n == 2 and cell in alive)}


cells = {(0, 1), (1, 2), (2, 0), (2, 1), (2, 2)}
for generation in range(5):
    print("generation", generation)
    for row in range(5):
        print(" ".join("#" if (row, column) in cells else "." for column in range(5)))
    cells = step(cells)
