"""Nested if statements for an admission check."""

applicants = [("Ali", 78, 70), ("Sara", 78, 40), ("Omar", 52, 90)]

for name, marks, test_score in applicants:
    if marks >= 60:
        if test_score >= 50:
            print(name, "is admitted")
        else:
            print(name, "failed the entry test")
    else:
        print(name, "does not meet the minimum marks")
