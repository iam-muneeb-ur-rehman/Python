"""Move zeros to the end, keeping the other numbers in order."""

numbers = [0, 1, 0, 3, 12, 0]

position = 0
for i, n in enumerate(numbers):
    if n != 0:
        numbers[position], numbers[i] = numbers[i], numbers[position]
        position += 1

print(numbers)
