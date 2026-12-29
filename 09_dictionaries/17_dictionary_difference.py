"""Compare two versions of a dictionary."""

old = {"host": "a", "port": 80, "debug": True}
new = {"host": "b", "port": 80, "tls": True}

print("Added:  ", {k: new[k] for k in new.keys() - old.keys()})
print("Removed:", {k: old[k] for k in old.keys() - new.keys()})
print("Changed:", {k: (old[k], new[k]) for k in old.keys() & new.keys() if old[k] != new[k]})
