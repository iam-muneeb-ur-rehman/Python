"""Solve equations and work with matrices."""

import numpy as np

a = np.array([[3, 1], [1, 2]])
b = np.array([9, 8])

print("solution:   ", np.linalg.solve(a, b))  # 3x + y = 9 and x + 2y = 8
print("determinant:", round(float(np.linalg.det(a)), 3))
print("inverse:\n", np.linalg.inv(a))
print("a times its inverse is 1:", np.allclose(a @ np.linalg.inv(a), np.eye(2)))
