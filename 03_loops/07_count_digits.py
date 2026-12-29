"""Count even, odd and zero digits."""

number = 1203450678
even = odd = zero = 0

for digit in str(number):
    if digit == "0":
        zero += 1
    elif int(digit) % 2 == 0:
        even += 1
    else:
        odd += 1

print(f"{number}: {even} even, {odd} odd, {zero} zero")
