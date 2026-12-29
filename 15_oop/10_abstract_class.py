"""An abstract class forces its children to fill in the gaps."""

from abc import ABC, abstractmethod


class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        """Pay an amount and return a message."""


class CashPayment(Payment):
    def pay(self, amount):
        return f"paid {amount} in cash"


print(CashPayment().pay(500))
try:
    Payment()
except TypeError as error:
    print("TypeError:", error)
