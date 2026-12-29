"""Accept any number of arguments."""


def total(*numbers):
    return sum(numbers)


def describe(title, **details):
    print(title)
    for key, value in details.items():
        print(f"  {key}: {value}")


print(total(1, 2, 3, 4, 5))
describe("Laptop", ram="16 GB", disk="512 GB", weight="1.4 kg")
