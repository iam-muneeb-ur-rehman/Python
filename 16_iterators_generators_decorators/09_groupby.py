"""Group neighbouring items with groupby."""

from itertools import groupby
from operator import itemgetter

people = [("Lahore", "Ali"), ("Karachi", "Sara"), ("Lahore", "Omar"), ("Karachi", "Hina")]
people.sort(key=itemgetter(0))  # groupby needs sorted data

for city, group in groupby(people, key=itemgetter(0)):
    print(city, [name for _, name in group])
