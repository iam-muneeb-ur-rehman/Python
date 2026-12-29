"""Mean, median, mode, variance and standard deviation."""

from collections import Counter

data = [4, 8, 6, 5, 3, 8, 9, 5, 8]
n = len(data)
ordered = sorted(data)

mean = sum(data) / n
median = ordered[n // 2] if n % 2 else (ordered[n // 2 - 1] + ordered[n // 2]) / 2
mode = Counter(data).most_common(1)[0][0]
variance = sum((x - mean) ** 2 for x in data) / (n - 1)

print(f"mean={mean:.2f} median={median} mode={mode}")
print(f"variance={variance:.2f} standard deviation={variance ** 0.5:.2f}")
