"""Huffman coding: short codes for common letters."""

import heapq
from collections import Counter


def huffman(text):
    heap = [(count, i, {letter: ""}) for i, (letter, count) in enumerate(Counter(text).items())]
    heapq.heapify(heap)
    next_id = len(heap)
    while len(heap) > 1:
        count_0, _, codes_0 = heapq.heappop(heap)
        count_1, _, codes_1 = heapq.heappop(heap)
        codes = {letter: "0" + code for letter, code in codes_0.items()}
        codes |= {letter: "1" + code for letter, code in codes_1.items()}
        heapq.heappush(heap, (count_0 + count_1, next_id, codes))
        next_id += 1
    return heap[0][2]


text = "mississippi river"
codes = huffman(text)
encoded = "".join(codes[letter] for letter in text)

print(dict(sorted(codes.items(), key=lambda item: len(item[1]))))
print(f"{len(text) * 8} bits became {len(encoded)} bits")
