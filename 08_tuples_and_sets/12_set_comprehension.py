"""Build a set with a comprehension."""

remainders = {n ** 2 % 7 for n in range(100)}
print("Squares leave these remainders after division by 7:", sorted(remainders))
