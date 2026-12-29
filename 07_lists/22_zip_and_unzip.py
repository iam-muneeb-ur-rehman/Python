"""Pair two lists, then separate them again."""

names = ["Ali", "Sara", "Omar"]
marks = [72, 91, 65]

pairs = list(zip(names, marks))
print(pairs)

names_again, marks_again = zip(*pairs)
print(names_again, marks_again)
