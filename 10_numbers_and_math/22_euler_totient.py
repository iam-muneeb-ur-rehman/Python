"""Count the numbers up to n that share no factor with n."""


def totient(n):
    result, divisor = n, 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            while n % divisor == 0:
                n //= divisor
            result -= result // divisor
        divisor += 1
    if n > 1:
        result -= result // n
    return result


for n in (9, 10, 97, 360):
    print(n, totient(n))
