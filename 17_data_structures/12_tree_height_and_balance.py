"""Height of a tree, and whether it is balanced."""


class Node:
    def __init__(self, left=None, right=None):
        self.left, self.right = left, right


def check(node):
    """Return (height, balanced)."""
    if node is None:
        return 0, True
    left_height, left_ok = check(node.left)
    right_height, right_ok = check(node.right)
    balanced = left_ok and right_ok and abs(left_height - right_height) <= 1
    return 1 + max(left_height, right_height), balanced


print(check(Node(Node(), Node(Node()))))
print(check(Node(Node(Node()))))
