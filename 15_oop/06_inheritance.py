"""A child class reuses and extends its parent."""


class Employee:
    def __init__(self, name, salary):
        self.name, self.salary = name, salary

    def describe(self):
        return f"{self.name} earns {self.salary:,}"


class Manager(Employee):
    def __init__(self, name, salary, team):
        super().__init__(name, salary)
        self.team = team

    def describe(self):
        return f"{super().describe()} and leads {len(self.team)} people"


print(Employee("Ali", 90_000).describe())
print(Manager("Sara", 150_000, ["Ali", "Omar"]).describe())
print(issubclass(Manager, Employee))
