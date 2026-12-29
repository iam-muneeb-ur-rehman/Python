"""Break a number into prime factors."""


def prime_factors(n):
    factors = []
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors


for n in (60, 97, 2026):
    print(n, "=", " x ".join(map(str, prime_factors(n))))
