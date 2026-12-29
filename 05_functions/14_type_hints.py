"""Type hints tell readers and tools what to expect."""


def average(values: list[float]) -> float | None:
    return sum(values) / len(values) if values else None


def repeat(text: str, times: int = 2) -> str:
    return text * times


print(average([2.5, 3.5]), average([]))
print(repeat("ab"))
print(repeat.__annotations__)
