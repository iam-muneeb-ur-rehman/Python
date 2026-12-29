"""Dijkstra: cheapest routes when no cost is negative."""

import heapq

ROADS = {
    "A": {"B": 4, "C": 1},
    "B": {"D": 1},
    "C": {"B": 2, "D": 5},
    "D": {},
}


def dijkstra(graph, start):
    costs, heap = {start: 0}, [(0, start)]
    while heap:
        cost, node = heapq.heappop(heap)
        if cost > costs[node]:
            continue  # an older, worse entry
        for neighbour, weight in graph[node].items():
            new_cost = cost + weight
            if new_cost < costs.get(neighbour, float("inf")):
                costs[neighbour] = new_cost
                heapq.heappush(heap, (new_cost, neighbour))
    return costs


print(dijkstra(ROADS, "A"))
