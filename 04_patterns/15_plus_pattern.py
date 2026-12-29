"""Plus sign made of stars."""

size = 7
middle = size // 2
for row in range(size):
    print("*" * size if row == middle else " " * middle + "*")
