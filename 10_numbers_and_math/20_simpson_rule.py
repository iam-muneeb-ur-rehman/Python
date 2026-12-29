"""Area under a curve with Simpson's rule."""


def simpson(f, a, b, steps=100):
    """The number of steps must be even."""
    h = (b - a) / steps
    total = f(a) + f(b)
    for i in range(1, steps):
        total += f(a + i * h) * (4 if i % 2 else 2)
    return total * h / 3


print(f"{simpson(lambda x: x ** 4, 0, 1):.8f} (exact answer: 0.2)")
