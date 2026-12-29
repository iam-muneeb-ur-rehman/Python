"""Kruskal: connect everything at the lowest cost, cheapest edge first."""


def kruskal(nodes, edges):
    parent = {node: node for node in nodes}

    def find(node):
        while parent[node] != node:
            node = parent[node]
        return node

    chosen = []
    for weight, a, b in sorted(edges):
        root_a, root_b = find(a), find(b)
        if root_a != root_b:
            parent[root_a] = root_b
            chosen.append((a, b, weight))
    return chosen


tree = kruskal("ABCD", [(1, "A", "B"), (4, "A", "C"), (3, "B", "C"), (2, "C", "D"), (5, "B", "D")])
print(tree, "total:", sum(weight for *_, weight in tree))
