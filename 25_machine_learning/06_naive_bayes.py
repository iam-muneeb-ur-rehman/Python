"""Tell spam from normal messages with naive Bayes."""

import math
from collections import Counter

MESSAGES = [
    ("win money now", "spam"), ("free prize win", "spam"), ("claim free money", "spam"),
    ("meeting at noon", "normal"), ("lunch at noon today", "normal"), ("see you today", "normal"),
]

words = {"spam": Counter(), "normal": Counter()}
for text, label in MESSAGES:
    words[label].update(text.split())
vocabulary = set(words["spam"]) | set(words["normal"])


def classify(text):
    scores = {}
    for label, counts in words.items():
        total = sum(counts.values()) + len(vocabulary)
        scores[label] = sum(math.log((counts[word] + 1) / total) for word in text.split())
    return max(scores, key=scores.get)


for text in ("win a free lunch", "meeting today", "money now"):
    print(f"{text}: {classify(text)}")
