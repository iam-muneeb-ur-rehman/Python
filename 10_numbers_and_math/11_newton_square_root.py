"""Square root with Newton's method, showing each guess."""


def square_root(n, tolerance=1e-12):
    guess = n
    while abs(guess * guess - n) > tolerance * n:
        guess = (guess + n / guess) / 2
        print(f"  {guess:.10f}")
    return guess


print(f"sqrt(2) = {square_root(2):.10f}")
