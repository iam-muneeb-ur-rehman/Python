"""Calculator that understands brackets and priorities."""

import re


class Calculator:
    def __init__(self, text):
        self.tokens = re.findall(r"\d+\.?\d*|[-+*/()]", text)

    def take(self, *wanted):
        if self.tokens and self.tokens[0] in wanted:
            return self.tokens.pop(0)
        return None

    def sum(self):
        value = self.product()
        while symbol := self.take("+", "-"):
            right = self.product()
            value = value + right if symbol == "+" else value - right
        return value

    def product(self):
        value = self.factor()
        while symbol := self.take("*", "/"):
            right = self.factor()
            value = value * right if symbol == "*" else value / right
        return value

    def factor(self):
        if self.take("-"):
            return -self.factor()
        if self.take("("):
            value = self.sum()
            self.take(")")
            return value
        return float(self.tokens.pop(0))


for text in ("2 + 3 * 4", "(2 + 3) * 4", "-(8 - 2) / 4", "2 * (3 + (4 - 1))"):
    print(text, "=", Calculator(text).sum())
