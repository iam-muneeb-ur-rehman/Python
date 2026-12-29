"""Square with an empty middle."""

size = 6
for row in range(size):
    for column in range(size):
        on_edge = row in (0, size - 1) or column in (0, size - 1)
        print("*" if on_edge else " ", end=" ")
    print()
