"""Print one number in four number systems."""

for n in (15, 64, 255):
    print(f"{n:>4}  bin {n:b}  oct {n:o}  hex {n:X}")

print(0xFF, 0o17, 0b101)
