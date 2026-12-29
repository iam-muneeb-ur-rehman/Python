"""Count the islands on a map."""

MAP = ["##..#", "#...#", "..#..", "##..#"]


def count_islands(rows):
    land = {(r, c) for r, row in enumerate(rows) for c, cell in enumerate(row) if cell == "#"}
    islands = 0
    while land:
        islands += 1
        stack = [land.pop()]
        while stack:
            r, c = stack.pop()
            for spot in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if spot in land:
                    land.remove(spot)
                    stack.append(spot)
    return islands


print(count_islands(MAP), "islands")
