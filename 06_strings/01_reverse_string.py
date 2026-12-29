"""Three ways to reverse a string."""

text = "python"

print(text[::-1])
print("".join(reversed(text)))

result = ""
for ch in text:
    result = ch + result
print(result)
