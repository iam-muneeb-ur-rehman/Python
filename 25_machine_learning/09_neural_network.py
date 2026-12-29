"""A small neural network learns XOR with backpropagation."""

import math
import random

DATA = [((0, 0), 0), ((0, 1), 1), ((1, 0), 1), ((1, 1), 0)]
HIDDEN = 4

random.seed(2)
hidden = [[random.uniform(-1, 1) for _ in range(3)] for _ in range(HIDDEN)]
output = [random.uniform(-1, 1) for _ in range(HIDDEN + 1)]


def sigmoid(z):
    return 1 / (1 + math.exp(-z))


def forward(x):
    inputs = [*x, 1]  # the 1 is the bias
    h = [sigmoid(sum(w * i for w, i in zip(neuron, inputs))) for neuron in hidden] + [1]
    return inputs, h, sigmoid(sum(w * i for w, i in zip(output, h)))


for _ in range(8000):
    for x, target in DATA:
        inputs, h, y = forward(x)
        delta = (y - target) * y * (1 - y)
        for i in range(HIDDEN):
            delta_h = delta * output[i] * h[i] * (1 - h[i])
            hidden[i] = [w - delta_h * value for w, value in zip(hidden[i], inputs)]
        output = [w - delta * value for w, value in zip(output, h)]

for x, target in DATA:
    print(x, f"{forward(x)[2]:.2f}", "expected", target)
