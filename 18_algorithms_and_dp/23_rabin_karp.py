"""Rabin-Karp search with a rolling hash."""


def rabin_karp(text, pattern, base=256, modulus=1_000_003):
    size = len(pattern)
    if size > len(text):
        return []
    top = pow(base, size - 1, modulus)
    wanted = window = 0
    for i in range(size):
        wanted = (wanted * base + ord(pattern[i])) % modulus
        window = (window * base + ord(text[i])) % modulus

    found = []
    for i in range(len(text) - size + 1):
        if window == wanted and text[i:i + size] == pattern:
            found.append(i)
        if i + size < len(text):
            window = ((window - ord(text[i]) * top) * base + ord(text[i + size])) % modulus
    return found


print(rabin_karp("the cat and the hat", "the"))
