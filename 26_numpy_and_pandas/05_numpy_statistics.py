"""Statistics along rows and columns."""

import numpy as np

marks = np.array([[70, 85, 90], [60, 75, 80], [95, 92, 98]])

print("per student:", marks.mean(axis=1).round(1))
print("best per subject:", marks.max(axis=0))
print("spread:", round(float(marks.std()), 2), "median:", np.median(marks))
print("ranking:", np.argsort(-marks.mean(axis=1)))
