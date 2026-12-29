"""Small anonymous functions."""

students = [("Ali", 72), ("Sara", 91), ("Omar", 65)]

print(sorted(students, key=lambda s: s[1], reverse=True))
print(max(students, key=lambda s: s[1])[0], "has the top marks")
print((lambda a, b: a + b)(3, 4))
