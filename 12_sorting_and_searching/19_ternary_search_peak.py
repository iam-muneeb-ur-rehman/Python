"""Find the peak of a curve with ternary search."""


def peak(f, low, high, tolerance=1e-7):
    while high - low > tolerance:
        third = (high - low) / 3
        a, b = low + third, high - third
        if f(a) < f(b):
            low = a
        else:
            high = b
    return (low + high) / 2


print(f"Peak at x = {peak(lambda x: -(x - 3) ** 2 + 5, 0, 10):.4f}")
