"""Dataclasses write the boring methods for you."""

from dataclasses import dataclass, field


@dataclass
class Order:
    customer: str
    items: list[str] = field(default_factory=list)
    paid: bool = False

    @property
    def size(self):
        return len(self.items)


order = Order("Hina")
order.items += ["book", "pen"]
print(order, order.size)
print(Order("Hina", ["book", "pen"]) == order)
