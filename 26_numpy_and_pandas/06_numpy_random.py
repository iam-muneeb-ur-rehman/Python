"""Random numbers with a generator."""

import numpy as np

rng = np.random.default_rng(seed=42)

heights = rng.normal(170, 8, size=10_000)
print(f"mean {heights.mean():.1f}, spread {heights.std():.1f}")
print("dice:", rng.integers(1, 7, size=10))
print("picks:", rng.choice(["a", "b", "c"], size=5, p=[0.7, 0.2, 0.1]))
