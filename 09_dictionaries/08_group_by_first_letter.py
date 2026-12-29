"""Group words by their first letter."""

words = ["apple", "mango", "apricot", "melon", "banana"]

groups = {}
for word in words:
    groups.setdefault(word[0], []).append(word)
print(groups)
