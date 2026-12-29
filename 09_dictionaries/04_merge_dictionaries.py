"""Merge dictionaries; later values win."""

defaults = {"theme": "light", "font": 12}
user = {"theme": "dark"}

print(defaults | user)
print({**defaults, **user})

defaults.update(user)
print(defaults)
