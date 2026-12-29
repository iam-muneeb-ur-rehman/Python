"""Create NumPy arrays and read parts of them."""

import numpy as np

a = np.array([[1, 2, 3], [4, 5, 6]])

print("shape:", a.shape, "size:", a.size)
print("second column:", a[:, 1], "last value:", a[1, -1])
print(np.arange(0, 10, 3), np.linspace(0, 1, 5))
print(a.reshape(3, 2))
