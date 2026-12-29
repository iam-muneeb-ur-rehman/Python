"""Tuples compare item by item, which suits version numbers."""

versions = [(3, 9, 1), (3, 13, 0), (2, 7, 18), (3, 9, 0)]

print(sorted(versions))
print("Newest:", max(versions))
print((1, 2, 3) < (1, 3))
