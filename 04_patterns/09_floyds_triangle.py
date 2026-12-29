"""Floyd's triangle: the count carries on across rows."""

number = 1
for row in range(1, 6):
    for _ in range(row):
        print(f"{number:>2}", end=" ")
        number += 1
    print()
