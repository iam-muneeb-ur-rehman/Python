"""Bank account with checks and a history."""

from dataclasses import dataclass, field


@dataclass
class Account:
    owner: str
    balance: int = 0
    history: list = field(default_factory=list)

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("a deposit must be positive")
        self.balance += amount
        self.history.append(("deposit", amount, self.balance))

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("not enough money")
        self.balance -= amount
        self.history.append(("withdraw", amount, self.balance))


account = Account("Ali")
account.deposit(5000)
account.withdraw(1200)
try:
    account.withdraw(9000)
except ValueError as error:
    print("Refused:", error)

for kind, amount, balance in account.history:
    print(f"{kind:<9}{amount:>6}  balance {balance}")
