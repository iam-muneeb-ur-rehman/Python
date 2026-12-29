"""Group points into clusters with k-means."""

from math import dist


def nearest(point, centres):
    return min(range(len(centres)), key=lambda i: dist(point, centres[i]))


def k_means(points, centres, rounds=10):
    for _ in range(rounds):
        clusters = [[] for _ in centres]
        for point in points:
            clusters[nearest(point, centres)].append(point)
        centres = [tuple(sum(axis) / len(axis) for axis in zip(*cluster)) for cluster in clusters]
    return centres, clusters


points = [(1, 1), (1.5, 2), (1, 1.5), (8, 8), (9, 9), (8.5, 8)]
centres, clusters = k_means(points, centres=points[:2])
for centre, cluster in zip(centres, clusters):
    print([round(value, 2) for value in centre], cluster)
