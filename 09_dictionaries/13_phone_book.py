"""A small phone book with search."""

contacts = {}


def add(name, number):
    contacts[name.title()] = number


def search(part):
    return {name: number for name, number in contacts.items() if part.lower() in name.lower()}


add("sara khan", "0300-0000001")
add("ali raza", "0300-0000002")
add("hina khan", "0300-0000003")

print(search("khan"))
print(search("zain") or "nobody found")
