"""Best way to cut a rod into pieces for sale."""


def cut_rod(prices, length):
    best = [(0, [])]
    for size in range(1, length + 1):
        options = []
        for cut in prices:
            if cut <= size:
                rest_price, rest_cuts = best[size - cut]
                options.append((prices[cut] + rest_price, [cut, *rest_cuts]))
        best.append(max(options))
    return best[length]


print(cut_rod({1: 1, 2: 5, 3: 8, 4: 9, 5: 10, 6: 17, 7: 17, 8: 20}, 8))
