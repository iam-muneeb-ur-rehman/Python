"""Find out whether a directed graph has a loop."""


def has_cycle(graph):
    done, path = set(), set()

    def visit(node):
        if node in path:
            return True
        if node in done:
            return False
        path.add(node)
        found = any(visit(neighbour) for neighbour in graph[node])
        path.remove(node)
        done.add(node)
        return found

    return any(visit(node) for node in graph)


print(has_cycle({"A": ["B"], "B": ["C"], "C": []}))
print(has_cycle({"A": ["B"], "B": ["C"], "C": ["A"]}))
