"""Check whether a number is prime."""


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


for n in (1, 2, 9, 97, 221):
    print(n, is_prime(n))
