"""Fast primality test for large numbers (Miller-Rabin)."""

import random


def is_probable_prime(n, rounds=20):
    if n < 4:
        return n in (2, 3)
    if n % 2 == 0:
        return False
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for _ in range(rounds):
        x = pow(random.randrange(2, n - 1), d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


print(is_probable_prime(2 ** 61 - 1))
print(is_probable_prime(2 ** 61 + 1))
print(is_probable_prime(561))  # 3 x 11 x 17, which fools simpler tests
