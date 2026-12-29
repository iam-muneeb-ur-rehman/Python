"""Convert kilometres to miles."""

KM_PER_MILE = 1.609344

for km in (1, 5, 10, 42.195):
    print(f"{km:>7} km = {km / KM_PER_MILE:.2f} miles")
