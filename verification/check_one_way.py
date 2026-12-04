#!/usr/bin/env python3
"""Check finite conditional source states and both one-way divergence bounds."""

from fractions import Fraction
from itertools import product
from math import fsum, hypot, isclose, log

from check_pairing import entry, source


def sender_effect():
    """Keep a complex phase and unequal amplitudes to detect transpose or wire errors."""
    amplitudes = {(0, 0): 1, (0, 1): 2j, (1, 1): 3}
    return {
        (u, v): a * complex(b).conjugate() / 14
        for u, a in amplitudes.items()
        for v, b in amplitudes.items()
    }


def depolarized_effect(effect, first, second, dimension, alpha):
    """Evaluate a matrix entry by retaining neither, one, or both effect registers."""
    x, y = first
    u, v = second
    replace = Fraction(1 - alpha, dimension)
    value = replace**2 * (first == second)
    if x == u:
        value += alpha * replace * sum(
            effect.get(((i, y), (i, v)), 0) for i in range(dimension)
        )
    if y == v:
        value += alpha * replace * sum(
            effect.get(((x, i), (u, i)), 0) for i in range(dimension)
        )
    return value + alpha**2 * effect.get((first, second), 0)


def check_quartet_conditioning(dimension, visibility, matching, reverse_outputs):
    state = source(dimension, visibility, matching)
    effect = sender_effect()
    alpha = visibility / (dimension + 1)
    port_pairs = tuple(product(range(dimension), repeat=2))
    diagonal = []
    for first, second in product(port_pairs, repeat=2):
        b1, b2 = first
        c1, c2 = second
        joint_entry = sum(
            amplitude * entry(state, (u1, b1, u2, b2), (v1, c1, v2, c2))
            for ((v1, v2), (u1, u2)), amplitude in effect.items()
        )
        output_row = first[::-1] if reverse_outputs else first
        output_col = second[::-1] if reverse_outputs else second
        expected = depolarized_effect(effect, output_row, output_col, dimension, alpha)
        assert abs(dimension**2 * joint_entry - expected) < 2e-15
        if first == second:
            diagonal.append(joint_entry.real)
    assert isclose(fsum(diagonal), 1 / dimension**2, rel_tol=0, abs_tol=2e-15)


def two_use_spectrum(dimension, alpha, weight):
    """Spectrum for the input sqrt(weight)|00> + sqrt(1-weight)|11>."""
    schmidt = [weight, 1 - weight] + [0] * (dimension - 2)
    diagonal = ((1 - alpha) / dimension) ** 2
    linear = alpha * (1 - alpha) / dimension
    eigenvalues = [
        diagonal + linear * (schmidt[i] + schmidt[j])
        for i, j in product(range(dimension), repeat=2)
        if (i, j) not in {(0, 0), (1, 1)}
    ]
    total = 2 * diagonal + 2 * linear + alpha**2
    difference = hypot(
        (2 * linear + alpha**2) * (2 * weight - 1),
        2 * alpha**2 * (weight * (1 - weight)) ** 0.5,
    )
    return eigenvalues + [(total + difference) / 2, (total - difference) / 2]


def bernoulli_divergence(first, second):
    return first * log(first / second) + (1 - first) * log((1 - first) / (1 - second))


def check_divergences(dimension, visibility, weight):
    alpha = visibility / (dimension + 1)
    q0 = 1 / dimension
    q1 = (1 - alpha) / dimension + alpha
    bounds = (2 * bernoulli_divergence(q1, q0), 2 * bernoulli_divergence(q0, q1))
    count = dimension**2
    eigenvalues = two_use_spectrum(dimension, alpha, weight)
    assert len(eigenvalues) == count
    assert min(eigenvalues) > 0
    assert isclose(fsum(eigenvalues), 1, rel_tol=0, abs_tol=1e-12)
    forwards = fsum(value * log(count * value) for value in eigenvalues)
    backwards = -fsum(log(count * value) for value in eigenvalues) / count
    for actual, bound in zip((forwards, backwards), bounds):
        assert actual <= bound + 1e-12
        if weight in (0, 1):
            assert isclose(actual, bound, rel_tol=0, abs_tol=1e-12)


def main():
    direct = ((0, 1), (2, 3))
    crossed = ((0, 3), (2, 1))
    for dimension, visibility in product((2, 3), (Fraction(1, 20), Fraction(1, 2), Fraction(1))):
        check_quartet_conditioning(dimension, visibility, direct, reverse_outputs=False)
        check_quartet_conditioning(dimension, visibility, crossed, reverse_outputs=True)
    print("One-way conditioning: 12 exact-source quartet cases agree to rounding.")

    for dimension, visibility, index in product(
        (2, 3, 4, 8, 32), (0.001, 0.05, 0.5, 1.0), range(101)
    ):
        check_divergences(dimension, visibility, index / 100)
    print("One-way divergence: 2,020 two-use inputs satisfy both bounds.")


if __name__ == "__main__":
    main()
