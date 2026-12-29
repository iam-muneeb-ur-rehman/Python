"""Greatest common divisor in one line."""


def gcd(a, b):
    return a if b == 0 else gcd(b, a % b)


print(gcd(84, 36), gcd(17, 5))
