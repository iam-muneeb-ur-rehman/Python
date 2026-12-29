"""Pass arguments by name, in any order."""


def book_ticket(passenger, origin, destination, seat="any"):
    return f"{passenger}: {origin} to {destination}, seat {seat}"


print(book_ticket("Sana", "Lahore", "Karachi"))
print(book_ticket(destination="Gilgit", passenger="Omar", origin="Islamabad", seat="12A"))
