"""Anagrams use the same letters in another order."""


def are_anagrams(a, b):
    def letters(text):
        return sorted(text.replace(" ", "").lower())

    return letters(a) == letters(b)


print(are_anagrams("Listen", "Silent"))
print(are_anagrams("Dormitory", "Dirty room"))
print(are_anagrams("Radar", "Sonar"))
