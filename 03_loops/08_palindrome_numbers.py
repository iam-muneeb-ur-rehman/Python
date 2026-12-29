"""Find palindromic numbers in a range."""

palindromes = []
for n in range(100, 300):
    if str(n) == str(n)[::-1]:
        palindromes.append(n)

print(palindromes)
