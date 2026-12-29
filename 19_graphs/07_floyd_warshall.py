"""Floyd-Warshall: shortest distance between every pair of nodes."""

INF = float("inf")


def floyd_warshall(distances):
    size = len(distances)
    d = [row[:] for row in distances]
    for middle in range(size):
        for i in range(size):
            for j in range(size):
                d[i][j] = min(d[i][j], d[i][middle] + d[middle][j])
    return d


for row in floyd_warshall([[0, 3, INF, 7], [8, 0, 2, INF], [5, INF, 0, 1], [2, INF, INF, 0]]):
    print(row)
