"""Store a graph as a dictionary of neighbours."""

from collections import defaultdict

roads = [("Lahore", "Multan"), ("Lahore", "Islamabad"), ("Multan", "Karachi")]

graph = defaultdict(set)
for a, b in roads:
    graph[a].add(b)
    graph[b].add(a)

for city in sorted(graph):
    print(f"{city}: {sorted(graph[city])}")
