"""Count a substring, with and without overlaps."""

text, part = "abababa", "aba"
overlapping = sum(text.startswith(part, i) for i in range(len(text)))

print("Without overlaps:", text.count(part))
print("With overlaps:   ", overlapping)
