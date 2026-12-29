"""Characters and their code points."""

for ch in "AaZz09 €":
    print(repr(ch), ord(ch))

print("From codes:", "".join(chr(n) for n in (80, 121, 116, 104, 111, 110)))
