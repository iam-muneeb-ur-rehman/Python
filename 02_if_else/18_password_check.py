"""Check the length and content of a password."""


def check(password):
    if len(password) < 8:
        return "too short"
    if password.isalpha():
        return "add at least one digit"
    if password.isdigit():
        return "add at least one letter"
    if password == password.lower():
        return "add at least one capital letter"
    return "accepted"


for password in ("abc", "onlyletters", "1234567890", "lower2026", "Radar2026"):
    print(f"{password}: {check(password)}")
