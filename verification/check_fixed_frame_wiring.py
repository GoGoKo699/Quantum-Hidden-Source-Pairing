"""Exact label probabilities and an independent alternating Gram eigenvalue."""
from fractions import Fraction
from itertools import permutations
from math import comb, factorial


def labels(k, n):
    d = 2**k
    coef = [1] + [0] * n
    for a in range(1 + k // 2):
        m = comb(k, a) - (comb(k, a - 1) if a else 0)
        s = k - 2 * a + 1
        coef = [sum(coef[t - h] * comb(m, h) * s**h
                    for h in range(min(t, m) + 1)) for t in range(n + 1)]
    return Fraction(factorial(n) * coef[-1], d**n)


def alternating(h, m):
    total = 0
    for perm in permutations(range(h)):
        seen = set()
        cycles = 0
        for u in perm:
            if u in seen:
                continue
            cycles += 1
            while u not in seen:
                seen.add(u)
                u = perm[u]
        total += (-1)**(h - cycles) * m**cycles
    return Fraction(total, m**h)


if __name__ == "__main__":
    for h in range(1, 8):
        for m in range(1, 7):
            assert alternating(h, m) == Fraction(factorial(h) * comb(m, h), m**h)
    assert labels(1, 2) == 0
    assert labels(2, 2) == Fraction(3, 8)
    assert labels(2, 3) == 0
    assert labels(3, 2) == Fraction(5, 8)
    print("two links, k = 2, 3", labels(2, 2), labels(3, 2))
