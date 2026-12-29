"""Compare sets."""

required = {"email", "password"}
form = {"email", "password", "phone"}

print(required <= form, required.issubset(form))
print(form >= required, form > form)
print("Missing:", required - {"email"})
