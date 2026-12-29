"""Shuffle and split data without mixing up the labels."""

import random


def train_test_split(rows, labels, test_share=0.25, seed=0):
    order = list(range(len(rows)))
    random.Random(seed).shuffle(order)
    cut = int(len(rows) * (1 - test_share))
    pairs = [(rows[i], labels[i]) for i in order]
    return pairs[:cut], pairs[cut:]


rows = list(range(8))
labels = ["even" if n % 2 == 0 else "odd" for n in rows]
train, test = train_test_split(rows, labels)

print("train:", train)
print("test: ", test)
