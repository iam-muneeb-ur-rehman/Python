"""Find unusual readings with an isolation forest."""

import numpy as np
from sklearn.ensemble import IsolationForest

rng = np.random.default_rng(0)
normal = rng.normal(loc=[50, 90], scale=[3, 5], size=(200, 2))  # speed, temperature
strange = np.array([[90, 90], [50, 160]])
readings = np.vstack([normal, strange])

model = IsolationForest(random_state=0).fit(readings)
scores = model.score_samples(readings)  # lower means stranger
for row in np.argsort(scores)[:2]:
    print(f"row {row}: speed {readings[row, 0]:.0f}, temperature {readings[row, 1]:.0f}")
