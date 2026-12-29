"""Catalan numbers count balanced bracket strings and binary trees."""

from math import comb

print([comb(2 * n, n) // (n + 1) for n in range(11)])
