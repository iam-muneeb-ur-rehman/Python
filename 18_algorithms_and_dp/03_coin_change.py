"""Fewest coins for an amount, and which ones."""


def coin_change(coins, amount):
    best = [[]] + [None] * amount
    for total in range(1, amount + 1):
        for coin in coins:
            if coin <= total and best[total - coin] is not None:
                option = best[total - coin] + [coin]
                if best[total] is None or len(option) < len(best[total]):
                    best[total] = option
    return best[amount]


print(coin_change([1, 5, 10, 25], 63))
print(coin_change([4, 6], 7))
