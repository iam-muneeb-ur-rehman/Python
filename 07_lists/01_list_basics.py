"""Create, read and change a list."""

fruits = ["mango", "apple", "banana"]

fruits.append("guava")
fruits.insert(1, "orange")
fruits.remove("apple")
last = fruits.pop()

print(fruits, "| removed:", last)
print(fruits[0], fruits[-1], len(fruits))
print("mango" in fruits, fruits.index("banana"))
