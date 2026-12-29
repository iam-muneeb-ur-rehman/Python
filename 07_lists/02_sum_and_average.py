"""Sum, average, smallest and largest without built-ins."""

numbers = [12, 45, 7, 23, 56, 9]

total, smallest, largest = 0, numbers[0], numbers[0]
for n in numbers:
    total += n
    if n < smallest:
        smallest = n
    if n > largest:
        largest = n

print(f"sum={total}, average={total / len(numbers):.2f}, min={smallest}, max={largest}")
