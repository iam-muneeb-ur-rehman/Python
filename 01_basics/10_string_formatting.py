"""Old and new ways to format text."""

item, price = "Notebook", 349.5

print("%s costs Rs %.2f" % (item, price))
print("{} costs Rs {:.2f}".format(item, price))
print(f"{item} costs Rs {price:.2f}")
print(f"|{item:<12}|{price:>10.2f}|{price:^12.1f}|")
