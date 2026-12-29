"""Prim: grow the cheapest network from one node."""

import heapq

NETWORK = {
    "A": {"B": 1, "C": 4},
    "B": {"A": 1, "C": 3, "D": 5},
    "C": {"A": 4, "B": 3, "D": 2},
    "D": {"B": 5, "C": 2},
}


def prim(graph, start):
    connected, total = {start}, 0
    heap = [(weight, node) for node, weight in graph[start].items()]
    heapq.heapify(heap)
    while heap:
        weight, node = heapq.heappop(heap)
        if node in connected:
            continue
        connected.add(node)
        total += weight
        for neighbour, cost in graph[node].items():
            heapq.heappush(heap, (cost, neighbour))
    return total


print("Cheapest network costs", prim(NETWORK, "A"))
