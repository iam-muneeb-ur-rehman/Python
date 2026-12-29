"""Reverse a linked list by turning its arrows around."""


class Node:
    def __init__(self, value, next_node=None):
        self.value, self.next = value, next_node


def reverse(head):
    previous = None
    while head:
        following = head.next
        head.next = previous
        previous, head = head, following
    return previous


def show(head):
    values = []
    while head:
        values.append(str(head.value))
        head = head.next
    return " -> ".join(values)


numbers = Node(1, Node(2, Node(3, Node(4))))
print(show(numbers))
print(show(reverse(numbers)))
