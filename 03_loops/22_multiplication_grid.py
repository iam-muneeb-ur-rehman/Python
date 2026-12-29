"""A multiplication grid with nested loops."""

size = 5

print("   ", *(f"{i:>3}" for i in range(1, size + 1)))
for row in range(1, size + 1):
    print(f"{row:>3}", end=" ")
    for column in range(1, size + 1):
        print(f"{row * column:>3}", end=" ")
    print()
