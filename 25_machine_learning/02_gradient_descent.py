"""Find the lowest point of a curve by walking downhill."""


def descend(gradient, x, rate=0.1, steps=50):
    for step in range(1, steps + 1):
        x -= rate * gradient(x)
        if step in (1, 5, 20, 50):
            print(f"step {step:>2}: x = {x:.4f}")
    return x


descend(lambda x: 2 * (x - 3), x=10)  # the curve is (x - 3) squared
