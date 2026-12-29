"""Chain several functions into one."""

from functools import reduce


def compose(*functions):
    return lambda value: reduce(lambda result, f: f(result), functions, value)


clean = compose(str.strip, str.lower, lambda s: s.replace(" ", "_"))
print(clean("  Radar Data File  "))
