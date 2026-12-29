"""Last person left when every k-th person leaves a circle."""


def last_index(people, step):
    return 0 if people == 1 else (last_index(people - 1, step) + step) % people


for people, step in ((7, 3), (41, 3)):
    print(f"{people} people, every {step}rd leaves: number {last_index(people, step) + 1} is last")
