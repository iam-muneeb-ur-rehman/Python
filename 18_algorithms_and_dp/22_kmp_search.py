"""Knuth-Morris-Pratt search: never step back in the text."""


def kmp_search(text, pattern):
    fallback, k = [0], 0
    for ch in pattern[1:]:
        while k and ch != pattern[k]:
            k = fallback[k - 1]
        k += ch == pattern[k]
        fallback.append(k)

    found, k = [], 0
    for i, ch in enumerate(text):
        while k and (k == len(pattern) or ch != pattern[k]):
            k = fallback[k - 1]
        k += ch == pattern[k]
        if k == len(pattern):
            found.append(i - k + 1)
    return found


print(kmp_search("ababcabcababd", "abab"))
print(kmp_search("aaaa", "aa"))
