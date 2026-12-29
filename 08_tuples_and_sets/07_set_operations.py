"""Union, intersection and differences."""

python = {"Ali", "Sara", "Omar"}
matlab = {"Sara", "Hina"}

print("Either:     ", sorted(python | matlab))
print("Both:       ", sorted(python & matlab))
print("Python only:", sorted(python - matlab))
print("Exactly one:", sorted(python ^ matlab))
