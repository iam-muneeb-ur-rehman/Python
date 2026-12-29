"""Count characters, words and sentences."""

import re

text = "Python is readable. It is popular too! Do you use it?"

print("Characters:", len(text))
print("Words:     ", len(text.split()))
print("Sentences: ", len(re.findall(r"[.!?]+", text)))
