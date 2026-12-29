"""Handle several errors at once with except* (Python 3.11+)."""


def check(form):
    errors = []
    if "@" not in form["email"]:
        errors.append(ValueError("email needs an @"))
    if not isinstance(form["age"], int):
        errors.append(TypeError("age must be a whole number"))
    if errors:
        raise ExceptionGroup("invalid form", errors)


try:
    check({"email": "ali.example.com", "age": "ten"})
except* ValueError as group:
    print("Value problems:", [str(e) for e in group.exceptions])
except* TypeError as group:
    print("Type problems: ", [str(e) for e in group.exceptions])
