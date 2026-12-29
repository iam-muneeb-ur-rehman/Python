"""Build lists with comprehensions."""

print([n ** 2 for n in range(8)])
print([n for n in range(30) if n % 7 == 0])
print(["even" if n % 2 == 0 else "odd" for n in range(4)])
print([(x, y) for x in "ab" for y in (1, 2)])
