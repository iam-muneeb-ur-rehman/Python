"""Split text on several separators at once."""

import re

print(re.split(r"[;,\s]+", "red, green;blue   yellow"))
print(re.split(r"(\d)", "a1b2c"))  # the group keeps the separators
