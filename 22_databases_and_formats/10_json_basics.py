"""Convert between Python objects and JSON."""

import json

text = '{"name": "Station 1", "range": 120, "online": true, "tags": ["sky", "sea"], "note": null}'
data = json.loads(text)
print(data["tags"][0], data["online"], data["note"])

data["range"] += 30
print(json.dumps(data, indent=2))
