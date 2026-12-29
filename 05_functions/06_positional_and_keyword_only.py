"""Force arguments to be positional (/) or named (*)."""


def power(base, exponent, /, *, modulo=None):
    return pow(base, exponent, modulo)


print(power(2, 10))
print(power(2, 10, modulo=1000))

try:
    power(base=2, exponent=10)
except TypeError as error:
    print("TypeError:", error)
