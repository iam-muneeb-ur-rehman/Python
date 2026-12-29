"""Replace a long if-elif chain with a dictionary of functions."""

import operator

OPERATIONS = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.truediv}


def evaluate(expression):
    left, symbol, right = expression.split()
    return OPERATIONS[symbol](float(left), float(right))


for expression in ("6 + 4", "6 - 4", "6 * 4", "6 / 4"):
    print(expression, "=", evaluate(expression))
