"""Breadth-first search: visit level by level."""

from collections import deque

GRAPH = {"A": "BC", "B": "DE", "C": "F", "D": "", "E": "F", "F": ""}


def bfs(graph, start):
    seen, queue = [start], deque([start])
    while queue:
        for neighbour in graph[queue.popleft()]:
            if neighbour not in seen:
                seen.append(neighbour)
                queue.append(neighbour)
    return seen


print(" -> ".join(bfs(GRAPH, "A")))
