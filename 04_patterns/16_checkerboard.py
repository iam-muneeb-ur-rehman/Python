"""Chess board pattern."""

for row in range(8):
    print("".join("##" if (row + column) % 2 else "  " for column in range(8)))
