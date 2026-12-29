"""Heart drawn from its equation."""

for y in range(12, -12, -2):
    line = ""
    for x in range(-15, 16):
        px, py = x * 0.08, y * 0.1
        inside = (px * px + py * py - 1) ** 3 - px * px * py ** 3 <= 0
        line += "*" if inside else " "
    print(line.rstrip())
