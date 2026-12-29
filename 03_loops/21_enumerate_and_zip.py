"""Loop with an index, and over two lists together."""

fruits = ["mango", "apple", "guava"]
prices = [250, 320, 180]

for position, fruit in enumerate(fruits, start=1):
    print(position, fruit)

for fruit, price in zip(fruits, prices):
    print(f"{fruit}: Rs {price}")
