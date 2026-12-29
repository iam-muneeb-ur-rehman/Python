"""Wrap a paragraph and align text."""

import textwrap

text = "Python wraps long paragraphs for you, so every line stays within the width you choose."

for line in textwrap.wrap(text, width=30):
    print(f"|{line:<30}|")
print(f"|{'right':>30}|")
print(f"|{'centre':^30}|")
