"""Binary search tree with insert, search and delete."""


class Node:
    def __init__(self, key):
        self.key, self.left, self.right = key, None, None


def insert(node, key):
    if node is None:
        return Node(key)
    if key < node.key:
        node.left = insert(node.left, key)
    elif key > node.key:
        node.right = insert(node.right, key)
    return node


def contains(node, key):
    while node and node.key != key:
        node = node.left if key < node.key else node.right
    return node is not None


def delete(node, key):
    if node is None:
        return None
    if key < node.key:
        node.left = delete(node.left, key)
    elif key > node.key:
        node.right = delete(node.right, key)
    elif node.left is None or node.right is None:
        return node.left or node.right
    else:  # two children: use the next larger key
        successor = node.right
        while successor.left:
            successor = successor.left
        node.key = successor.key
        node.right = delete(node.right, successor.key)
    return node


def in_order(node):
    return in_order(node.left) + [node.key] + in_order(node.right) if node else []


root = None
for key in (50, 30, 70, 20, 40, 60, 80):
    root = insert(root, key)
print(in_order(root), contains(root, 60), contains(root, 65))

root = delete(root, 50)
print(in_order(root), "root:", root.key)
