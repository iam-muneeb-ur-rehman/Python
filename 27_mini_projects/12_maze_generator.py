"""Carve a random maze with depth-first search."""

import random


def make_maze(rows, columns, seed=None):
    rng = random.Random(seed)
    grid = [["#"] * (2 * columns + 1) for _ in range(2 * rows + 1)]
    grid[1][1] = " "
    stack = [(1, 1)]
    while stack:
        r, c = stack[-1]
        options = []
        for nr, nc in ((r + 2, c), (r - 2, c), (r, c + 2), (r, c - 2)):
            if 0 < nr < 2 * rows and 0 < nc < 2 * columns and grid[nr][nc] == "#":
                options.append((nr, nc))
        if not options:
            stack.pop()
            continue
        nr, nc = rng.choice(options)
        grid[(r + nr) // 2][(c + nc) // 2] = grid[nr][nc] = " "
        stack.append((nr, nc))
    return ["".join(row) for row in grid]


print("\n".join(make_maze(6, 14, seed=2026)))
