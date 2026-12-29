"""A frozenset can be a key or sit inside another set."""

distances = {
    frozenset({"Lahore", "Islamabad"}): 375,
    frozenset({"Lahore", "Multan"}): 340,
}

print(distances[frozenset({"Islamabad", "Lahore"})], "km")
