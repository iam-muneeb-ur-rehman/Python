"""A queue made of two stacks."""


class Queue:
    def __init__(self):
        self.incoming, self.outgoing = [], []

    def put(self, item):
        self.incoming.append(item)

    def get(self):
        if not self.outgoing:
            while self.incoming:
                self.outgoing.append(self.incoming.pop())
        return self.outgoing.pop()


queue = Queue()
queue.put("a")
queue.put("b")
print(queue.get())
queue.put("c")
print(queue.get(), queue.get())
