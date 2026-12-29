"""Use several CPU cores for heavy calculations."""

from concurrent.futures import ProcessPoolExecutor


def count_primes(limit):
    return sum(all(n % d for d in range(2, int(n ** 0.5) + 1)) for n in range(2, limit))


if __name__ == "__main__":
    limits = [5_000, 10_000, 20_000]
    with ProcessPoolExecutor() as pool:
        for limit, count in zip(limits, pool.map(count_primes, limits)):
            print(f"{count} primes below {limit}")
