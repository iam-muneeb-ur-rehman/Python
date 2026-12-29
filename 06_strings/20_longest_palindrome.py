"""Longest palindrome inside a string (expand around each centre)."""


def longest_palindrome(text):
    best = ""
    for centre in range(len(text)):
        for left, right in ((centre, centre), (centre, centre + 1)):
            while left >= 0 and right < len(text) and text[left] == text[right]:
                left -= 1
                right += 1
            best = max(best, text[left + 1:right], key=len)
    return best


print(longest_palindrome("forgeeksskeegfor"))
print(longest_palindrome("banana"))
