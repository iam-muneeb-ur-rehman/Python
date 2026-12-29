"""Longest prefix shared by all words."""


def common_prefix(words):
    prefix = ""
    for letters in zip(*words):
        if len(set(letters)) > 1:
            break
        prefix += letters[0]
    return prefix


print(common_prefix(["telecom", "telephone", "television"]))
print(repr(common_prefix(["cat", "dog"])))
