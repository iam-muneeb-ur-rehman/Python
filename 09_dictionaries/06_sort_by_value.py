"""Sort a dictionary by value."""

marks = {"Ali": 72, "Sara": 91, "Omar": 65}

print(dict(sorted(marks.items(), key=lambda item: item[1], reverse=True)))
print("Highest:", max(marks, key=marks.get))
