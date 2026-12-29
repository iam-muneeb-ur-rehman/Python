"""Segment tree: change values and ask for range sums quickly."""


class SegmentTree:
    def __init__(self, numbers):
        self.size = len(numbers)
        self.tree = [0] * self.size + list(numbers)
        for i in range(self.size - 1, 0, -1):
            self.tree[i] = self.tree[2 * i] + self.tree[2 * i + 1]

    def update(self, index, value):
        i = index + self.size
        self.tree[i] = value
        while i > 1:
            i //= 2
            self.tree[i] = self.tree[2 * i] + self.tree[2 * i + 1]

    def total(self, start, end):
        """Sum of positions start to end - 1."""
        result, left, right = 0, start + self.size, end + self.size
        while left < right:
            if left % 2:
                result += self.tree[left]
                left += 1
            if right % 2:
                right -= 1
                result += self.tree[right]
            left //= 2
            right //= 2
        return result


tree = SegmentTree([5, 3, 8, 6, 2])
print(tree.total(1, 4))
tree.update(2, 10)
print(tree.total(1, 4), tree.total(0, 5))
