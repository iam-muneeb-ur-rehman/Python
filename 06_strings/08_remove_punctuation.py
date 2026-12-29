"""Remove punctuation with a translation table."""

import string

text = "Hello!!! Is this... a test? Yes, it is."
table = str.maketrans("", "", string.punctuation)
print(text.translate(table))
