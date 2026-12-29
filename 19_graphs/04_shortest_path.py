"""Shortest path in a graph without weights."""

from collections import deque

GRAPH = {"A": "BC", "B": "ADE", "C": "AF", "D": "B", "E": "BF", "F": "CE"}


def shortest_path(graph, start, goal):
    came_from, queue = {start: None}, deque([start])
    while queue:
        node = queue.popleft()
        if node == goal:
            path = []
            while node:
                path.append(node)
                node = came_from[node]
            return path[::-1]
        for neighbour in graph[node]:
            if neighbour not in came_from:
                came_from[neighbour] = node
                queue.append(neighbour)
    return None


print(shortest_path(GRAPH, "D", "F"))
