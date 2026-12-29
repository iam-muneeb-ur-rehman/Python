"""Sort by one key, by several keys, and in reverse."""

words = ["pear", "fig", "banana", "kiwi"]
people = [("Sara", 30), ("Ali", 25), ("Omar", 30)]

print(sorted(words, key=len))
print(sorted(people, key=lambda p: (-p[1], p[0])))

words.sort(reverse=True)
print(words)
