"""Season of a month (northern hemisphere)."""


def season(month):
    match month:
        case 12 | 1 | 2:
            return "winter"
        case 3 | 4 | 5:
            return "spring"
        case 6 | 7 | 8:
            return "summer"
        case 9 | 10 | 11:
            return "autumn"
        case _:
            return "no such month"


for month in (1, 4, 7, 10, 13):
    print(month, "->", season(month))
