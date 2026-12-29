"""Power by repeated squaring."""


def power(base, exponent):
    result = 1
    while exponent > 0:
        if exponent % 2 == 1:
            result *= base
        base *= base
        exponent //= 2
    return result


print(power(3, 13), 3 ** 13)
print(power(2, 100))
