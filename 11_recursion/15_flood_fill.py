"""Paint a connected area, like the bucket tool."""

image = [list("..##."), list(".###."), list("..#.."), list("##...")]


def fill(row, column, old, new):
    if not (0 <= row < len(image) and 0 <= column < len(image[0])):
        return
    if image[row][column] != old:
        return
    image[row][column] = new
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        fill(row + dr, column + dc, old, new)


fill(0, 0, ".", "o")
print("\n".join("".join(row) for row in image))
