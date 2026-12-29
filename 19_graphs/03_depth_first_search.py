"""Depth-first search, with recursion and with a stack."""

GRAPH = {"A": "BC", "B": "DE", "C": "F", "D": "", "E": "F", "F": ""}


def dfs(graph, node, seen=None):
    seen = [] if seen is None else seen
    seen.append(node)
    for neighbour in graph[node]:
        if neighbour not in seen:
            dfs(graph, neighbour, seen)
    return seen


def dfs_with_stack(graph, start):
    seen, stack = [], [start]
    while stack:
        node = stack.pop()
        if node not in seen:
            seen.append(node)
            stack.extend(reversed(graph[node]))
    return seen


print(" -> ".join(dfs(GRAPH, "A")))
print(" -> ".join(dfs_with_stack(GRAPH, "A")))
