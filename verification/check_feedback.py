#!/usr/bin/env python3
"""Exact collision weights from finite quantum measurements, plus KL checks."""

from fractions import Fraction
from itertools import product
from math import e, fsum, log

from check_pairing import source


def measurement_vector(blocks, choices, dimension=2):
    """Unnormalized local vectors on one wire or two, entangled within a pair.

    Use the previous outcome to choose the phase of the next local basis.
    For qudits above dimension two only the all-Bell event is used.
    """
    state = {(-1,) * sum(map(len, blocks)): 1}
    previous = 0
    for block, choice in zip(blocks, choices):
        if dimension > 2:
            assert len(block) == 2 and choice == 0
            local = {(i, i): 1 for i in range(dimension)}
        else:
            phase = 1j if previous % 2 else 1
            sign, shift = divmod(choice, 2) if len(block) == 2 else (choice, 0)
            local = {}
            for x in (0, 1):
                label = (x, x ^ shift) if len(block) == 2 else (x,)
                local[label] = (-1)**(x * sign) * phase**x
        previous = choice
        expanded = {}
        for key, a in state.items():
            for label, b in local.items():
                row = list(key)
                for i, j in zip(block, label):
                    row[i] = j
                expanded[tuple(row)] = a * b
        state = expanded
    assert all(-1 not in key for key in state)
    return state


def overlap(vector, permutation):
    # All vectors here have unit Gaussian integer amplitudes on their support.
    # The sums and products are small enough to represent exactly.
    value = sum(a.conjugate() * vector.get(tuple(x[i] for i in permutation), 0)
                for x, a in vector.items())
    assert value.imag == 0 and value.real == int(value.real)
    return Fraction(int(value.real), len(vector))


def matching(length):
    return tuple((2*i, 2*i + 1) for i in range(length))


def collision_weights(vector, length):
    """Invert all subset moments by differences, without eliminating leaves."""
    result = {}
    for bits in product((0, 1), repeat=length):
        permutation = [i ^ bits[i//2] for i in range(2*length)]
        result[bits] = overlap(vector, permutation)
    for j in range(length):
        for bits in result:
            if not bits[j]:
                companion = bits[:j] + (1,) + bits[j+1:]
                result[bits] -= result[companion]
    assert sum(result.values()) == 1
    return result


def likelihood(weights, dimension, visibility):
    alpha = visibility / (dimension + 1)
    return sum(w * (1-alpha)**bits.count(0) * (1+(dimension-1)*alpha)**sum(bits)
               for bits, w in weights.items())


def check_measurement(blocks, forest):
    length = sum(map(len, blocks)) // 2
    totals = {bits: 0 for bits in product((0, 1), repeat=length)}
    records = []
    for choices in product(*(range(2**len(block)) for block in blocks)):
        v = measurement_vector(blocks, choices)
        weights = collision_weights(v, length)
        if forest:
            assert min(weights.values()) >= 0
        for bits, weight in weights.items():
            totals[bits] += weight
        records.append(weights)
        theta = Fraction(2, 5)
        density = source(2, theta, matching(length))
        born = sum(c * overlap(v, perm) for perm, c in density.items())
        assert 4**length * born == likelihood(weights, 2, theta)
    assert all(total == 2**length for total in totals.values())
    return records


def solve(matrix):
    """Solve a nonsingular rational system with its RHS in the last column."""
    for i in range(len(matrix)):
        pivot = matrix[i][i]
        assert pivot
        row = [x / pivot for x in matrix[i]]
        for j, other in enumerate(matrix):
            if j != i:
                matrix[j] = [x - other[i]*y for x, y in zip(other, row)]
        matrix[i] = row
    return [row[-1] for row in matrix]


def cycle_event(length, dimension):
    # Direct inversion of physical probabilities at L+1 visibilities.
    # No positivity, combinatorial or swap-moment formula enters the inversion.
    blocks = [(2*i+1, (2*i+2) % (2*length)) for i in range(length)]
    v = measurement_vector(blocks, [0]*length, dimension)
    matrix = []
    for i in range(length+1):
        theta = Fraction(i, length)
        density = source(dimension, theta, matching(length))
        prob = sum(c * overlap(v, perm) for perm, c in density.items())
        alpha = theta / (dimension+1)
        row = [(1-alpha)**(length-k) * (1+(dimension-1)*alpha)**k
               for k in range(length+1)]
        matrix.append(row + [prob * dimension**(2*length)])
    coeff = solve(matrix)
    assert coeff[-2] == Fraction(length * (1-dimension), dimension**(length-1))
    assert coeff[-2] < 0
    return coeff[-2]


def check_two_colors():
    """Use a complete cyclic measurement and change visibility on one edge at a time."""
    records = check_measurement([(1, 2), (3, 0)], forest=False)
    assert any(min(w.values()) < 0 for w in records)
    for theta in (Fraction(1, 64), Fraction(1, 5), Fraction(1, 2)):
        ell = [1-theta/3, 1+theta/3]
        laws = []
        for j in range(3):
            law = [sum(w * ell[0]**bits[:j].count(0) * ell[1]**sum(bits[:j])
                       for bits, w in record.items()) / len(records) for record in records]
            assert min(law) > 0 and sum(law) == 1
            laws.append(law)
        for path in (laws, laws[::-1]):
            for low, high in zip(path, path[1:]):
                moment = sum(p * (p/q)**2 for p, q in zip(high, low))
                exponent = 3 if path[0] == laws[0] else -2
                assert moment <= sum(x**exponent for x in ell) / 2
            kl = fsum(p * log(p/q) for p, q in zip(path[-1], path[0]))
            assert 0 < kl <= 10 * e * 2 * theta**2


def main():
    for length in (2, 3, 4):
        blocks = [(0,)] + [(2*i+1, 2*i+2) for i in range(length-1)]
        blocks.append((2*length-1,))
        check_measurement(blocks, forest=True)
    print("Paths passed for 2, 3 and 4 links with adaptive local bases.")
    for d in (2, 3):
        print(f"Cycle coefficients at d={d}:", [str(cycle_event(n, d)) for n in (2, 4, 6)])
    check_two_colors()
    print("Both likelihood moment directions and both KL bounds passed.")


if __name__ == "__main__":
    main()
