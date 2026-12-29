"""Test a model on every part of the data in turn."""


def folds(count, parts):
    for part in range(parts):
        test = list(range(part, count, parts))
        yield [i for i in range(count) if i not in test], test


def nearest_label(known, x):
    return min(known, key=lambda item: abs(item[0] - x))[1]


data = [(n, "low" if n < 50 else "high") for n in range(5, 100, 8)]
scores = []
for train, test in folds(len(data), parts=4):
    known = [data[i] for i in train]
    correct = sum(nearest_label(known, data[i][0]) == data[i][1] for i in test)
    scores.append(correct / len(test))

print("Score of each part:", [round(score, 2) for score in scores])
print(f"Average: {sum(scores) / len(scores):.2f}")
