"""Longest word of a sentence."""

sentence = "Embedded systems need careful testing"
words = sentence.split()
longest = max(words, key=len)

print(longest, len(longest))
print(sorted(words, key=len))
