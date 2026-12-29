"""Check whether a letter is a vowel or a consonant."""

for ch in "aBz9E":
    if not ch.isalpha():
        print(ch, "is not a letter")
    elif ch.lower() in "aeiou":
        print(ch, "is a vowel")
    else:
        print(ch, "is a consonant")
