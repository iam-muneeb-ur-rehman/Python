"""Four ways to walk through a binary tree."""

from collections import deque


class Node:
    def __init__(self, value, left=None, right=None):
        self.value, self.left, self.right = value, left, right


def preorder(node):
    return [node.value, *preorder(node.left), *preorder(node.right)] if node else []


def inorder(node):
    return [*inorder(node.left), node.value, *inorder(node.right)] if node else []


def postorder(node):
    return [*postorder(node.left), *postorder(node.right), node.value] if node else []


def by_level(root):
    queue, levels = deque([root]), []
    while queue:
        levels.append([node.value for node in queue])
        for _ in range(len(queue)):
            node = queue.popleft()
            queue.extend(child for child in (node.left, node.right) if child)
    return levels


tree = Node(1, Node(2, Node(4), Node(5)), Node(3))
print("Preorder: ", preorder(tree))
print("Inorder:  ", inorder(tree))
print("Postorder:", postorder(tree))
print("By level: ", by_level(tree))
