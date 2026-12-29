"""Find a loop in a linked list with a slow and a fast pointer."""


class Node:
    def __init__(self, value):
        self.value, self.next = value, None


def cycle_start(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            slow = head
            while slow is not fast:
                slow, fast = slow.next, fast.next
            return slow
    return None


nodes = [Node(n) for n in range(6)]
for a, b in zip(nodes, nodes[1:]):
    a.next = b
print("Loop:", cycle_start(nodes[0]))

nodes[-1].next = nodes[2]
print("The loop starts at", cycle_start(nodes[0]).value)
