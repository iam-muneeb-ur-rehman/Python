"""Sets keep each value once."""

colours = {"red", "green", "red", "blue"}
colours.add("yellow")
colours.discard("purple")  # no error when it is missing

print(len(colours), sorted(colours))
print("red" in colours)
print(type({}).__name__, type(set()).__name__)  # {} is a dictionary
