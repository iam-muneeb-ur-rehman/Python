"""Instance, class and static methods."""


class Date:
    def __init__(self, year, month, day):
        self.year, self.month, self.day = year, month, day

    @classmethod
    def from_text(cls, text):
        return cls(*map(int, text.split("-")))

    @staticmethod
    def is_leap(year):
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

    def pretty(self):
        return f"{self.day:02}/{self.month:02}/{self.year}"


print(Date.from_text("2026-12-29").pretty())
print(Date.is_leap(2028))
