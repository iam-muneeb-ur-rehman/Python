"""Bring features to the same scale."""

from statistics import mean, pstdev


def min_max(values):
    low, high = min(values), max(values)
    return [round((x - low) / (high - low), 2) for x in values]


def standardise(values):
    average, spread = mean(values), pstdev(values)
    return [round((x - average) / spread, 2) for x in values]


salaries = [40_000, 55_000, 70_000, 120_000]
print("0 to 1:      ", min_max(salaries))
print("standardised:", standardise(salaries))
