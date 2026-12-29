"""Count vowels and consonants."""

text = "Telecommunication Engineering"
vowels = sum(ch in "aeiou" for ch in text.lower())
letters = sum(ch.isalpha() for ch in text)

print("Vowels:    ", vowels)
print("Consonants:", letters - vowels)
