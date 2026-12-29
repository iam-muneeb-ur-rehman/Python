"""A* search: find a path by heading towards the goal."""

import heapq

GRID = ["S..#....", ".#.#.##.", ".#...#..", ".####.#.", "......#G"]


def find(symbol):
    return next((r, row.index(symbol)) for r, row in enumerate(GRID) if symbol in row)


def a_star(start, goal):
    def guess(spot):
        return abs(spot[0] - goal[0]) + abs(spot[1] - goal[1])

    heap, steps, came_from = [(guess(start), start)], {start: 0}, {}
    while heap:
        _, spot = heapq.heappop(heap)
        if spot == goal:
            path = [spot]
            while spot in came_from:
                spot = came_from[spot]
                path.append(spot)
            return path[::-1]
        r, c = spot
        for new in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            inside = 0 <= new[0] < len(GRID) and 0 <= new[1] < len(GRID[0])
            if not inside or GRID[new[0]][new[1]] == "#":
                continue
            if new not in steps or steps[spot] + 1 < steps[new]:
                steps[new] = steps[spot] + 1
                came_from[new] = spot
                heapq.heappush(heap, (steps[new] + guess(new), new))
    return None


path = a_star(find("S"), find("G"))
for r, row in enumerate(GRID):
    print("".join("*" if (r, c) in path and cell == "." else cell for c, cell in enumerate(row)))
print(len(path) - 1, "steps")
