"""Doubly linked list, readable from both ends."""


class Node:
    def __init__(self, value):
        self.value = value
        self.previous = self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = self.tail = None

    def append(self, value):
        node = Node(value)
        if self.tail is None:
            self.head = self.tail = node
        else:
            node.previous = self.tail
            self.tail.next = node
            self.tail = node

    def forward(self):
        node = self.head
        while node:
            yield node.value
            node = node.next

    def backward(self):
        node = self.tail
        while node:
            yield node.value
            node = node.previous


stations = DoublyLinkedList()
for name in ("Karachi", "Multan", "Lahore"):
    stations.append(name)
print(list(stations.forward()))
print(list(stations.backward()))
