"""Vigenere cipher: a keyword decides each shift."""

from itertools import cycle


def vigenere(text, keyword, direction=1):
    shifts = cycle(ord(letter) - ord("a") for letter in keyword)
    result = ""
    for ch in text.lower():
        if ch.isalpha():
            ch = chr((ord(ch) - ord("a") + direction * next(shifts)) % 26 + ord("a"))
        result += ch
    return result


secret = vigenere("hello from pakistan", "lemon")
print(secret)
print(vigenere(secret, "lemon", direction=-1))
