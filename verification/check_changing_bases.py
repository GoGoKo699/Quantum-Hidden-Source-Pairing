"""How long must hidden port frames persist?"""
from fractions import Fraction as F
from itertools import combinations

d = 3
a = F(1, (d+1)**2)
# Two tensor copies have a two-dimensional permutation commutant.
m = [1, 1, 2]
purity = (1-a)**2*m[0] + 2*(1-a)*a*m[1] + a*a*m[2]
assert purity == 1+a*a
assert 1-a+a*m[1] == 1
print("Two-shot excess", purity-1)
for t in range(2, 13):
    edges = list(map(set, combinations(range(t), 2)))
    common = sum(len(i & j) == 1 for i in edges for j in edges)
    assert common == len(edges)*2*(t-2)
print("OK")
