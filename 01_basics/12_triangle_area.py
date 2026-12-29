"""Triangle area from its three sides (Heron's formula)."""

a, b, c = 5, 6, 7
s = (a + b + c) / 2
area = (s * (s - a) * (s - b) * (s - c)) ** 0.5
print(f"Area = {area:.2f}")
