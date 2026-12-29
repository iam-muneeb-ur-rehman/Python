"""Fit a line to data with least squares."""


def fit(xs, ys):
    mean_x, mean_y = sum(xs) / len(xs), sum(ys) / len(ys)
    slope = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys))
    slope /= sum((x - mean_x) ** 2 for x in xs)
    return slope, mean_y - slope * mean_x


hours, marks = [1, 2, 3, 4, 5], [52, 57, 66, 70, 80]
slope, intercept = fit(hours, marks)

print(f"marks = {slope:.1f} * hours + {intercept:.1f}")
print(f"6 hours -> {slope * 6 + intercept:.0f} marks")
