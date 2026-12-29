"""x to the power n with few multiplications."""


def power(x, n):
    if n == 0:
        return 1
    half = power(x, n // 2)
    return half * half * (x if n % 2 else 1)


print(power(2, 10), power(3, 5))
