"""Skip values with continue and stop with break."""

for n in range(1, 20):
    if n % 3 == 0:
        continue  # skip multiples of 3
    if n > 10:
        break  # leave the loop
    print(n, end=" ")
print()
