"""Print on the way down and again on the way back."""


def down_and_up(n):
    if n == 0:
        print("turn", end=" ")
        return
    print(n, end=" ")
    down_and_up(n - 1)
    print(n, end=" ")


down_and_up(4)
print()
