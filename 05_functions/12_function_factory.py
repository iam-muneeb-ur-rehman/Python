"""Build functions with a function."""


def make_multiplier(factor):
    def multiply(x):
        return x * factor

    return multiply


double, triple = make_multiplier(2), make_multiplier(3)
print(double(7), triple(7))
