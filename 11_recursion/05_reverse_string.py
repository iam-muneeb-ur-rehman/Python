"""Reverse a string with recursion."""


def reverse(text):
    return text if len(text) < 2 else reverse(text[1:]) + text[0]


print(reverse("recursion"))
