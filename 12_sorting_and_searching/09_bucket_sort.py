"""Bucket sort for numbers between 0 and 1."""


def bucket_sort(numbers, bucket_count=5):
    buckets = [[] for _ in range(bucket_count)]
    for n in numbers:
        buckets[min(int(n * bucket_count), bucket_count - 1)].append(n)
    return [n for bucket in buckets for n in sorted(bucket)]


print(bucket_sort([0.78, 0.17, 0.39, 0.26, 0.72, 0.94, 0.21]))
