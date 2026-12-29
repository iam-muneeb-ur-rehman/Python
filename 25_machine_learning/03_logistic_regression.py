"""Predict yes or no with logistic regression, trained from scratch."""

import math


def sigmoid(z):
    return 1 / (1 + math.exp(-z))


hours = [0.5, 1, 1.5, 2, 3, 3.5, 4, 5]
passed = [0, 0, 0, 0, 1, 1, 1, 1]

weight = bias = 0.0
for _ in range(5000):
    errors = [sigmoid(weight * x + bias) - y for x, y in zip(hours, passed)]
    weight -= 0.1 * sum(error * x for error, x in zip(errors, hours)) / len(hours)
    bias -= 0.1 * sum(errors) / len(hours)

for x in (1, 2.5, 4):
    print(f"{x} hours: {sigmoid(weight * x + bias):.0%} chance to pass")
