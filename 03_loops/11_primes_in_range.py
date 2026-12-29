"""List the primes between two numbers."""

start, end = 10, 60
primes = []

for n in range(start, end + 1):
    for divisor in range(2, int(n ** 0.5) + 1):
        if n % divisor == 0:
            break
    else:  # no divisor found
        primes.append(n)

print(primes)
