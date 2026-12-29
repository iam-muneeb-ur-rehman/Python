"""Groups of pages that can all reach each other (Tarjan's algorithm)."""

LINKS = {"A": "B", "B": "C", "C": "AD", "D": "E", "E": "D", "F": "E"}


def tarjan(graph):
    order, low, stack, groups = {}, {}, [], []

    def visit(node):
        order[node] = low[node] = len(order)
        stack.append(node)
        for neighbour in graph[node]:
            if neighbour not in order:
                visit(neighbour)
                low[node] = min(low[node], low[neighbour])
            elif neighbour in stack:
                low[node] = min(low[node], order[neighbour])
        if low[node] == order[node]:
            start = stack.index(node)
            groups.append(sorted(stack[start:]))
            del stack[start:]

    for node in graph:
        if node not in order:
            visit(node)
    return groups


print(tarjan(LINKS))
