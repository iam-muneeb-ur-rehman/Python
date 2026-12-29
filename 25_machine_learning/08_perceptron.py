"""A single neuron learns the AND gate."""

DATA = [((0, 0), 0), ((0, 1), 0), ((1, 0), 0), ((1, 1), 1)]


def predict(inputs, weights, bias):
    return int(sum(w * x for w, x in zip(weights, inputs)) + bias > 0)


weights, bias = [0.0, 0.0], 0.0
for _ in range(20):
    for inputs, target in DATA:
        error = target - predict(inputs, weights, bias)
        weights = [w + 0.1 * error * x for w, x in zip(weights, inputs)]
        bias += 0.1 * error

for inputs, target in DATA:
    print(inputs, "->", predict(inputs, weights, bias), "expected", target)
