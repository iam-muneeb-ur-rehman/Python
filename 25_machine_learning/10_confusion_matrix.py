"""Precision, recall and F1 from predictions."""

actual = [1, 1, 1, 0, 0, 0, 0, 1, 0, 1]
predicted = [1, 0, 1, 0, 0, 1, 0, 1, 0, 1]

pairs = list(zip(actual, predicted))
found, missed = pairs.count((1, 1)), pairs.count((1, 0))
false_alarms, quiet = pairs.count((0, 1)), pairs.count((0, 0))

precision = found / (found + false_alarms)
recall = found / (found + missed)

print(f"found {found}, missed {missed}, false alarms {false_alarms}, correctly quiet {quiet}")
print(f"accuracy  {(found + quiet) / len(pairs):.2f}")
print(f"precision {precision:.2f}")
print(f"recall    {recall:.2f}")
print(f"F1        {2 * precision * recall / (precision + recall):.2f}")
