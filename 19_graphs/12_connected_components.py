"""Split a graph into its separate groups."""

GRAPH = {1: [2], 2: [1, 3], 3: [2], 4: [5], 5: [4], 6: []}


def components(graph):
    seen, groups = set(), []
    for start in graph:
        if start in seen:
            continue
        group, stack = set(), [start]
        while stack:
            node = stack.pop()
            if node not in group:
                group.add(node)
                stack.extend(graph[node])
        seen |= group
        groups.append(sorted(group))
    return groups


print(components(GRAPH))
