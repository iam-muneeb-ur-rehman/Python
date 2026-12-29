"""Flatten a nested dictionary into dotted keys."""


def flatten(data, prefix=""):
    flat = {}
    for key, value in data.items():
        if isinstance(value, dict):
            flat |= flatten(value, f"{prefix}{key}.")
        else:
            flat[prefix + key] = value
    return flat


print(flatten({"db": {"host": "localhost", "port": 5432}, "debug": True}))
