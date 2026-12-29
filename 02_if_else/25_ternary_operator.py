"""The one-line if-else expression."""

for number in (4, 9):
    kind = "even" if number % 2 == 0 else "odd"
    print(number, kind)

for score in (91, 67, 22):
    result = "distinction" if score >= 80 else "pass" if score >= 40 else "fail"
    print(score, result)
