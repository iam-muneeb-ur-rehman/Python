"""Letter X made of stars."""

size = 7
for row in range(size):
    for column in range(size):
        print("*" if column in (row, size - 1 - row) else " ", end="")
    print()
