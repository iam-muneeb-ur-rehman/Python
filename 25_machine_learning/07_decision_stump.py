"""The smallest decision tree: one question."""


def most_common(labels):
    return max(set(labels), key=labels.count)


def best_question(values, labels):
    best = (0, None, None, None)
    for limit in sorted(set(values))[1:]:
        below = [label for value, label in zip(values, labels) if value < limit]
        above = [label for value, label in zip(values, labels) if value >= limit]
        correct = below.count(most_common(below)) + above.count(most_common(above))
        if correct > best[0]:
            best = (correct, limit, most_common(below), most_common(above))
    return best


temperature = [15, 18, 21, 25, 28, 33]
ice_cream = ["no", "no", "no", "yes", "yes", "yes"]
correct, limit, below, above = best_question(temperature, ice_cream)
print(f"below {limit} C: {below}, otherwise: {above} ({correct}/{len(temperature)} correct)")
