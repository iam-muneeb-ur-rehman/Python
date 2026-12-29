"""Find the links whose loss would split a network."""

NETWORK = {1: [2, 3], 2: [1, 3], 3: [1, 2, 4], 4: [3, 5], 5: [4]}


def bridges(graph):
    order, low, found = {}, {}, []

    def visit(node, parent):
        order[node] = low[node] = len(order)
        for neighbour in graph[node]:
            if neighbour == parent:
                continue
            if neighbour in order:
                low[node] = min(low[node], order[neighbour])
            else:
                visit(neighbour, node)
                low[node] = min(low[node], low[neighbour])
                if low[neighbour] > order[node]:
                    found.append((node, neighbour))

    visit(next(iter(graph)), None)
    return found


print(bridges(NETWORK))
