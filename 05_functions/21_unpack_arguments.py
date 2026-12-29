"""Spread a list or a dictionary into arguments."""


def introduce(name, city, job):
    return f"{name} from {city} works as a {job}"


as_list = ["Zara", "Multan", "teacher"]
as_dict = {"job": "pilot", "name": "Hamid", "city": "Quetta"}

print(introduce(*as_list))
print(introduce(**as_dict))
