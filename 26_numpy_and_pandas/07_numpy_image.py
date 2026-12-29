"""Treat a picture as an array of numbers."""

import numpy as np

image = np.zeros((6, 10), dtype=int)
image[1:5, 2:8] = 1  # a bright box

print("\n".join("".join(".#"[pixel] for pixel in row) for row in image))
edges = np.abs(np.diff(image, axis=1))
print("edges per row:", edges.sum(axis=1))
print("looks the same in a mirror:", np.array_equal(image, image[:, ::-1]))
