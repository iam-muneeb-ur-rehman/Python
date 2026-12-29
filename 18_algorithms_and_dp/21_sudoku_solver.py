"""Solve a Sudoku with backtracking."""

PUZZLE = """
53..7....
6..195...
.98....6.
8...6...3
4..8.3..1
7...2...6
.6....28.
...419..5
....8..79
""".split()


def allowed(grid, row, column):
    used = set(grid[row]) | {grid[r][column] for r in range(9)}
    top, left = row // 3 * 3, column // 3 * 3
    used |= {grid[r][c] for r in range(top, top + 3) for c in range(left, left + 3)}
    return [digit for digit in "123456789" if digit not in used]


def solve(grid):
    empty = [(r, c) for r in range(9) for c in range(9) if grid[r][c] == "."]
    if not empty:
        return True
    # start with the cell that has the fewest choices
    row, column = min(empty, key=lambda cell: len(allowed(grid, *cell)))
    for digit in allowed(grid, row, column):
        grid[row][column] = digit
        if solve(grid):
            return True
        grid[row][column] = "."
    return False


grid = [list(line) for line in PUZZLE]
print("Solved:", solve(grid))
for line in grid:
    print(" ".join(line))
