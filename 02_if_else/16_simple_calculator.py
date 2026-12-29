"""A four-function calculator with match-case."""


def calculate(a, operator, b):
    match operator:
        case "+":
            return a + b
        case "-":
            return a - b
        case "*":
            return a * b
        case "/":
            return a / b if b != 0 else "cannot divide by zero"
        case _:
            return "unknown operator"


for a, operator, b in ((8, "+", 2), (8, "-", 2), (8, "*", 2), (8, "/", 2), (8, "/", 0)):
    print(a, operator, b, "=", calculate(a, operator, b))
