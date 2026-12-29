"""Create, read, change and delete keys."""

phone = {"brand": "Nokia", "year": 2003}

phone["colour"] = "blue"
phone["year"] = 2004
removed = phone.pop("colour")

print(phone, "| removed:", removed)
print(phone.get("price", "no price"))
print("brand" in phone, len(phone))
