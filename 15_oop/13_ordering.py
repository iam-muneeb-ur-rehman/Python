"""Make objects sortable with total_ordering."""

from functools import total_ordering


@total_ordering
class Version:
    def __init__(self, text):
        self.parts = tuple(map(int, text.split(".")))

    def __eq__(self, other):
        return self.parts == other.parts

    def __lt__(self, other):
        return self.parts < other.parts

    def __repr__(self):
        return ".".join(map(str, self.parts))


versions = [Version("1.10.0"), Version("1.9.3"), Version("2.0.0")]
print(sorted(versions))
print(Version("1.10.0") >= Version("1.9.3"))
