"""Check whether two sets share anything."""

morning = {"Ali", "Sara"}
evening = {"Omar", "Hina"}
print(morning.isdisjoint(evening))

evening.add("Ali")
print(morning.isdisjoint(evening), morning & evening)
