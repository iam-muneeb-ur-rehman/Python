"""Count the paths through a grid with obstacles."""

GRID = ["...#", ".#..", "...."]


def count_paths(grid):
    ways = [0] * len(grid[0])
    ways[0] = 1
    for row in grid:
        for column, cell in enumerate(row):
            if cell == "#":
                ways[column] = 0
            elif column:
                ways[column] += ways[column - 1]
    return ways[-1]


print(count_paths(GRID), "paths from the top left to the bottom right")
