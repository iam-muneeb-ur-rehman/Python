"""Find a path through a maze with backtracking."""

MAZE = ["S.#.", "..#.", "#...", "##.E"]


def solve(row, column, path):
    inside = 0 <= row < len(MAZE) and 0 <= column < len(MAZE[0])
    if not inside or MAZE[row][column] == "#" or (row, column) in path:
        return None
    path = [*path, (row, column)]
    if MAZE[row][column] == "E":
        return path
    for dr, dc in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        found = solve(row + dr, column + dc, path)
        if found:
            return found
    return None


print(solve(0, 0, []))
