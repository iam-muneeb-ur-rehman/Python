"""Fix some arguments in advance with functools.partial."""

from functools import partial

from_binary = partial(int, base=2)
print_row = partial(print, sep=" | ")

print(from_binary("101101"))
print_row("name", "city", "marks")
print_row("Sara", "Lahore", 91)
