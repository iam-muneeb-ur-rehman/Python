"""Unique words of a text."""

import re

text = "The car sends a message. The message reaches the brake."
words = set(re.findall(r"[a-z]+", text.lower()))
print(len(words), sorted(words))
