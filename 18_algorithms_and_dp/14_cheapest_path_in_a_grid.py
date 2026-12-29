"""Cheapest path through a grid, moving right or down."""


def cheapest_path(grid):
    costs = [float("inf")] * len(grid[0])
    costs[0] = 0
    for row in grid:
        costs[0] += row[0]
        for column in range(1, len(row)):
            costs[column] = row[column] + min(costs[column], costs[column - 1])
    return costs[-1]


print(cheapest_path([[1, 3, 1], [1, 5, 1], [4, 2, 1]]))
