"""Estimate the strength of a password in bits."""

import math
import string

GROUPS = (string.ascii_lowercase, string.ascii_uppercase, string.digits, string.punctuation + " ")
COMMON = {"password", "123456", "qwerty", "pakistan"}


def strength(password):
    if password.lower() in COMMON:
        return 0
    alphabet = sum(len(group) for group in GROUPS if any(ch in group for ch in password))
    return len(password) * math.log2(alphabet)


for password in ("qwerty", "sunflower", "Sunfl0wer!", "blue tractor sings loudly"):
    bits = strength(password)
    label = "weak" if bits < 45 else "fair" if bits < 70 else "strong"
    print(f"{password}: {bits:.0f} bits, {label}")
