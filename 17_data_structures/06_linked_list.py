"""Singly linked list."""


class Node:
    def __init__(self, value, next_node=None):
        self.value, self.next = value, next_node


class LinkedList:
    def __init__(self, values=()):
        self.head = None
        for value in reversed(list(values)):
            self.push_front(value)

    def push_front(self, value):
        self.head = Node(value, self.head)

    def remove(self, value):
        previous, node = None, self.head
        while node and node.value != value:
            previous, node = node, node.next
        if node is None:
            return False
        if previous:
            previous.next = node.next
        else:
            self.head = node.next
        return True

    def __iter__(self):
        node = self.head
        while node:
            yield node.value
            node = node.next


items = LinkedList([1, 2, 3, 4])
items.push_front(0)
print(items.remove(2), items.remove(9))
print(" -> ".join(map(str, items)))
