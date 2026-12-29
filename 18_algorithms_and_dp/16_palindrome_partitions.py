"""Every way to cut text into palindromes."""


def partitions(text):
    if not text:
        return [[]]
    result = []
    for end in range(1, len(text) + 1):
        part = text[:end]
        if part == part[::-1]:
            result += [[part, *rest] for rest in partitions(text[end:])]
    return result


print(partitions("aab"))
