"""Loop backwards and in steps."""

print(list(range(10, 0, -1)))
print(list(range(0, 21, 5)))

for letter in reversed("abc"):
    print(letter, end=" ")
print()
