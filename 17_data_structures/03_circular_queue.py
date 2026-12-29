"""Fixed-size queue that reuses its space."""


class CircularQueue:
    def __init__(self, capacity):
        self.slots = [None] * capacity
        self.head = self.size = 0

    def put(self, item):
        if self.size == len(self.slots):
            return False
        self.slots[(self.head + self.size) % len(self.slots)] = item
        self.size += 1
        return True

    def get(self):
        if self.size == 0:
            return None
        item = self.slots[self.head]
        self.head = (self.head + 1) % len(self.slots)
        self.size -= 1
        return item


queue = CircularQueue(3)
print([queue.put(n) for n in (1, 2, 3, 4)])  # the 4 does not fit
print(queue.get(), queue.put(4), queue.slots)
