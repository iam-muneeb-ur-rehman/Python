"""Bellman-Ford: handles negative costs and finds negative loops."""


def bellman_ford(edges, nodes, start):
    costs = dict.fromkeys(nodes, float("inf"))
    costs[start] = 0
    for _ in range(len(nodes) - 1):
        for a, b, weight in edges:
            costs[b] = min(costs[b], costs[a] + weight)
    if any(costs[a] + weight < costs[b] for a, b, weight in edges):
        raise ValueError("the graph has a negative loop")
    return costs


print(bellman_ford([("A", "B", 4), ("A", "C", 2), ("C", "B", -1), ("B", "D", 3)], "ABCD", "A"))
try:
    bellman_ford([("A", "B", 1), ("B", "A", -2)], "AB", "A")
except ValueError as error:
    print("Error:", error)
