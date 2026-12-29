"""Capitalise each word by hand."""

text = "machine learning for safer systems"
words = [word[0].upper() + word[1:] for word in text.split()]

print(" ".join(words))
print(text.title())  # the built-in way
