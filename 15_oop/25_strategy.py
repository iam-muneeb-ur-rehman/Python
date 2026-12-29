"""Strategy: swap the algorithm without changing the class."""


def no_discount(total):
    return total


def student_discount(total):
    return total * 0.8


def bulk_discount(total):
    return total * 0.9 if total > 5000 else total


class Checkout:
    def __init__(self, strategy=no_discount):
        self.strategy = strategy

    def pay(self, *prices):
        return self.strategy(sum(prices))


for strategy in (no_discount, student_discount, bulk_discount):
    print(f"{strategy.__name__}: {Checkout(strategy).pay(4000, 2000):.0f}")
