"""Find whole numbers and decimals in text."""

import re

text = "Speed 80, temperature -4.5 and distance 1200.75 km"
print(re.findall(r"-?\d+(?:\.\d+)?", text))
