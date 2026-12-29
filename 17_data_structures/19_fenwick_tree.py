"""Fenwick tree: running totals that can change."""


class FenwickTree:
    def __init__(self, size):
        self.tree = [0] * (size + 1)

    def add(self, index, amount):
        """index starts at 1."""
        while index < len(self.tree):
            self.tree[index] += amount
            index += index & -index

    def prefix_sum(self, index):
        total = 0
        while index:
            total += self.tree[index]
            index -= index & -index
        return total


sales = FenwickTree(7)
for day, amount in enumerate((4, 2, 7, 1, 3, 9, 5), start=1):
    sales.add(day, amount)
print("First 3 days:", sales.prefix_sum(3))

sales.add(2, 10)
print("After a late sale:", sales.prefix_sum(3))
print("Days 4 to 6:", sales.prefix_sum(6) - sales.prefix_sum(3))
