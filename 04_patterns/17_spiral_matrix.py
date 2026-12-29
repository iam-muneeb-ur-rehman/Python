"""Fill a square matrix in a spiral."""

size = 5
grid = [[0] * size for _ in range(size)]
row, column = 0, 0
step_row, step_column = 0, 1  # start by moving right

for number in range(1, size * size + 1):
    grid[row][column] = number
    r, c = row + step_row, column + step_column
    if not (0 <= r < size and 0 <= c < size) or grid[r][c]:
        step_row, step_column = step_column, -step_row  # turn right
    row, column = row + step_row, column + step_column

for line in grid:
    print(" ".join(f"{n:>2}" for n in line))
