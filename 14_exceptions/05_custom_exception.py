"""Create your own exception with extra information."""


class InsufficientFunds(Exception):
    def __init__(self, balance, amount):
        self.missing = amount - balance
        super().__init__(f"balance {balance} is {self.missing} short")


def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFunds(balance, amount)
    return balance - amount


print(withdraw(500, 200))
try:
    withdraw(500, 800)
except InsufficientFunds as error:
    print(error, "| missing:", error.missing)
