"""Fibonacci with recursion, and how many calls it needs."""

calls = 0


def fibonacci(n):
    global calls
    calls += 1
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


print(fibonacci(20), "after", calls, "calls")
