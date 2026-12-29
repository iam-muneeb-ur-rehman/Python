"""Find triples that add up to zero with two pointers."""


def three_sum(numbers):
    numbers, found = sorted(numbers), set()
    for i, first in enumerate(numbers):
        left, right = i + 1, len(numbers) - 1
        while left < right:
            total = first + numbers[left] + numbers[right]
            if total == 0:
                found.add((first, numbers[left], numbers[right]))
            if total < 0:
                left += 1
            else:
                right -= 1
    return sorted(found)


print(three_sum([-1, 0, 1, 2, -1, -4]))
