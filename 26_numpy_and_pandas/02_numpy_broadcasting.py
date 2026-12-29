"""Combine arrays of different shapes."""

import numpy as np

prices = np.array([[100, 200, 300], [50, 60, 70]])

print(prices * np.array([0.9, 0.5, 1.0]))  # one factor per column
print(prices + np.array([[10], [20]]))  # one number per row
print(np.arange(1, 5)[:, None] * np.arange(1, 5))  # multiplication table
