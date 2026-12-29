"""Check for a palindrome, ignoring spaces, case and punctuation."""


def is_palindrome(text):
    letters = [ch.lower() for ch in text if ch.isalnum()]
    return letters == letters[::-1]


for text in ("A man, a plan, a canal: Panama", "Never odd or even", "Python"):
    print(f"{text!r}: {is_palindrome(text)}")
