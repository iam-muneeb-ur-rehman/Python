"""Write bytes as text with hex and Base64 (this is not encryption)."""

import base64

data = "Sensor 7 ✓".encode()
print(data.hex(" "))

encoded = base64.b64encode(data).decode()
print(encoded)
print(base64.b64decode(encoded).decode())
