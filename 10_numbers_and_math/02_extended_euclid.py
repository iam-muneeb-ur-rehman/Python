"""Extended Euclid: find x and y with ax + by = gcd(a, b)."""


def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = extended_gcd(b, a % b)
    return g, y, x - a // b * y


a, b = 240, 46
g, x, y = extended_gcd(a, b)
print(f"{a}*({x}) + {b}*({y}) = {g}")
