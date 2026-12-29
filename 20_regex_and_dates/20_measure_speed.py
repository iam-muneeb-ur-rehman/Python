"""Compare the speed of two ways to build a string."""

from timeit import timeit


def with_plus():
    text = ""
    for n in range(1000):
        text += str(n)
    return text


def with_join():
    return "".join(str(n) for n in range(1000))


for function in (with_plus, with_join):
    print(f"{function.__name__}: {timeit(function, number=300) * 1000:.1f} ms")
