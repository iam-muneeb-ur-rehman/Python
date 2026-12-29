"""Find a root by halving an interval."""


def bisect(f, low, high, tolerance=1e-9):
    if f(low) * f(high) > 0:
        raise ValueError("the function must change sign between low and high")
    while high - low > tolerance:
        middle = (low + high) / 2
        if f(low) * f(middle) <= 0:
            high = middle
        else:
            low = middle
    return (low + high) / 2


print(f"x^3 - x - 2 = 0 at x = {bisect(lambda x: x ** 3 - x - 2, 1, 2):.6f}")
