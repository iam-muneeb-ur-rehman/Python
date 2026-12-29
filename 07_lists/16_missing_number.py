"""Find the missing number from 1 to n."""

numbers = [1, 2, 4, 5, 6, 7, 8]
n = len(numbers) + 1
print("Missing:", n * (n + 1) // 2 - sum(numbers))
