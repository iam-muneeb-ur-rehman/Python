"""Caesar cipher: shift the letters, then find the key by trying all of them."""

from string import ascii_lowercase as lower
from string import ascii_uppercase as upper


def caesar(text, key):
    shifted = lower[key:] + lower[:key] + upper[key:] + upper[:key]
    return text.translate(str.maketrans(lower + upper, shifted))


secret = caesar("Meet me at the station", 3)
print(secret)
print(caesar(secret, -3))

key = next(key for key in range(26) if " the " in caesar(secret, -key))
print("Key found by trying:", key)
