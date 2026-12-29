"""What changed between two lists."""

before = ["a.py", "b.py", "c.py"]
after = ["a.py", "c.py", "d.py"]

print("Added:  ", sorted(set(after) - set(before)))
print("Removed:", sorted(set(before) - set(after)))
