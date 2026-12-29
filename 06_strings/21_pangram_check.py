"""A pangram uses every letter of the alphabet."""

from string import ascii_lowercase

for text in ("The quick brown fox jumps over the lazy dog", "Hello world"):
    missing = set(ascii_lowercase) - set(text.lower())
    if missing:
        print(f"{text!r} misses {len(missing)} letters")
    else:
        print(f"{text!r} is a pangram")
