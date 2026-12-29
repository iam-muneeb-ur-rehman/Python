"""Parameters with default values."""


def order_pizza(size="medium", slices=8, extra_cheese=False):
    cheese = "extra cheese" if extra_cheese else "normal cheese"
    return f"{size} pizza, {slices} slices, {cheese}"


print(order_pizza())
print(order_pizza("large"))
print(order_pizza("small", 4, True))
