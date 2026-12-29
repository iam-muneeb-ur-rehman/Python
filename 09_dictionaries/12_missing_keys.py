"""Four safe ways to handle a missing key."""

settings = {"volume": 7}

print(settings.get("theme", "light"))
print(settings.setdefault("font", 12), settings)

if "theme" not in settings:
    print("no theme set")

try:
    settings["theme"]
except KeyError as error:
    print("KeyError:", error)
