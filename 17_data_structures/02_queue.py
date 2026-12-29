"""Queue: first in, first out."""

from collections import deque


class Queue:
    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        return self._items.popleft()

    def __len__(self):
        return len(self._items)


printer = Queue()
for job in ("report.pdf", "photo.jpg"):
    printer.enqueue(job)
while printer:
    print("Printing", printer.dequeue())
