"""Priority queue: the most urgent job comes first."""

import heapq
from itertools import count


class PriorityQueue:
    def __init__(self):
        self._heap, self._order = [], count()

    def push(self, priority, item):
        # the counter keeps equal priorities in arrival order
        heapq.heappush(self._heap, (priority, next(self._order), item))

    def pop(self):
        return heapq.heappop(self._heap)[2]

    def __len__(self):
        return len(self._heap)


jobs = PriorityQueue()
jobs.push(3, "send report")
jobs.push(1, "fix server")
jobs.push(1, "answer alarm")
while jobs:
    print(jobs.pop())
