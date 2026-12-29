"""Change several items at once with slices."""

numbers = [1, 2, 3, 4, 5, 6]

numbers[1:3] = [20, 30]
print(numbers)

numbers[4:] = []
print(numbers)

numbers[::2] = ["x", "y"]
print(numbers)

del numbers[0]
print(numbers)
