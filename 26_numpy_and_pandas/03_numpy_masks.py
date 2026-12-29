"""Select and change values with conditions."""

import numpy as np

temperatures = np.array([21, 35, 18, 40, 28])

print(temperatures[temperatures > 30])
print(np.where(temperatures > 30, "hot", "fine"))

temperatures[temperatures > 36] = 36
print(temperatures, "hottest at position", np.argmax(temperatures))
