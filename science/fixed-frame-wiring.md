# Certifying a Bell wiring in unknown local frames

There are two banks of n labeled qubit ports. A uniformly random permutation connects them. Each of k shots supplies a fresh Bell pair on every link, with the same wiring. Each port applies its own fixed unknown qubit rotation across all shots. A joint receiver must either identify the entire permutation correctly or reject, for every frame choice. Optimize acceptance in the worst frame.

**The optimum is a birthday probability.** At one port decompose the k qubits into total spin j, with spin dimension and multiplicity

```math
d_j=2j+1,\quad
m_j=\binom{k}{k/2-j}-\binom{k}{k/2-j-1},\quad D=2^k.
```

Here j descends from $`k/2`$ in unit steps to zero or one half, and a negative lower binomial index gives zero. Draw n independent labels $`(j,a)`$, with $`1\le a\le m_j`$ and probability $`d_j/D`$ for **each** such label. The optimum equals the probability of no equal labels. For two shots the spin labels have masses $`1/4,3/4`$, both with multiplicity one. Two pairs therefore give acceptance $`3/8`$.

This combines the [persistent port frames](https://github.com/GoGoKo699/Quantum-Hidden-Source-Pairing/blob/7f647ca0bd495be3d4f9628fad93c9c79bf2488b/science/extension.md) with the [exact wiring filter](https://github.com/GoGoKo699/Bell-Wiring-Reliability/blob/020cdb0b3815a69b1066b22d18801f62bfc04544/science/result.md). The emission here is entangled and the matching is bipartite. The earlier mixed-source purity test permits errors. The filter for aligned Bell pairs applies only after resolving which degrees of freedom survive frame averaging.

## What survives a fixed rotation

One port carries the direct sum of spin spaces tensored with multiplicity spaces. Adding spin halves gives the spin decomposition. Each spin j contains one vector at each magnetic number from $`-j`$ to j. Subtracting neighboring magnetic level sizes gives the formula for $`m_j`$. Rotations act trivially on the multiplicities.

Use conjugate changes of basis on opposite banks. For a true link the k Bell pairs form a maximally entangled state of dimension D. Its component at j is a product of maximally entangled vectors of dimensions $`d_j,m_j`$, with squared norm $`d_jm_j/D`$. Independent rotations at its endpoints act only on the first vector. This is the repeated-copy symmetry used in [universal entanglement concentration](https://arxiv.org/abs/quant-ph/0109028), here with the partners unknown.

For a converse average each port's rotation independently over Haar measure, once for the full batch. By irreducibility this removes coherences between spins and replaces the spin factors by independent maximally mixed states. The multiplicity pair remains intact. Reading the orthogonal spin labels first loses nothing on this average. Conditional on both banks' lists, links must match equal spins. All such wirings have equal likelihood and form a uniform product of permutation problems, one for each spin with occupancy $`h_j`$. The mixed spin factors depend only on the lists and give no further information.

## Why joint filtering cannot improve the product

For one group of h pairs with multiplicity dimension m, the remaining pure-state Gram matrix has entries $`m^{c(g^{-1}g')-h}`$, with c the number of cycles. The Gram matrix for the complete candidate list is the tensor product over j. Random relabelings within each group make conclusive probability uniform over candidates without altering average acceptance. If that probability is p, a successful isometry records orthogonal candidate labels, so the Gram matrix minus $`pI`$ is positive semidefinite, being the Gram matrix of the rejected components.

In a single group the alternating vector has eigenvalue

```math
\sum_{\sigma\in S_h}\mathrm{sgn}(\sigma)m^{c(\sigma)-h}
=\frac{m(m-1)\cdots(m-h+1)}{m^h}.
```

To see this, sum signs over permutations fixing each length-h word on m symbols. A repeated symbol pairs the stabilizer terms by a transposition, while each word with distinct symbols contributes one. Taking the tensor product of alternating vectors bounds p by the product of these probabilities, including zero when any $`h_j>m_j`$.

Measure the two multiplicity registers of each link in conjugate bases at their own ports, then accept exactly when every label on the first bank is distinct. Match by identical labels. No partner knowledge is needed to measure. The conditional success is exactly the product bound and the experiment works unchanged for every fixed frame. Thus averaging used for the converse is tight. Even one classical message between banks suffices.

## The critical scale

Let $`s_r=\sum_j m_j(d_j/D)^r`$ be the r-fold collision probability. Under the spin law $`d_jm_j/D`$ one has

```math
s_2=\mathbb E[d_j]/D,\qquad
\frac{\mathbb E[d_j]}{\sqrt{k}}\longrightarrow 2\sqrt{2/\pi}.
```

Indeed let $`X=k-2B`$ for a fair binomial B with k trials. The multiplicity formula gives

```math
\frac{\mathbb E[d_j]}{\sqrt{k}}
=\mathbb E\left[\mathbf1_{\{X\ge0\}}
\frac{2(X+1)^3}{\sqrt{k}(k+X+2)}\right].
```

The central limit theorem yields twice the positive-part third moment of a standard normal. The fourth moment of $`X/\sqrt{k}`$ is $`3-2/k`$, giving uniform integrability.

If $`n^2\sqrt{k}/2^k\to\lambda\in(0,\infty)`$, the mean number of equal pairs tends to $`\mu=\sqrt{2/\pi}\lambda`$ and $`n\max_j d_j/D\to0`$. For each fixed factorial moment of order r, disjoint edges give $`(n)_{2r}s_2^r/2^r\to\mu^r`$, with falling factorial notation. An overlap graph with v nonisolated vertices in c components contributes at most a constant times

```math
(n^2s_2)^c\,(n\max_j d_j/D)^{v-2c},
```

since a component of size h costs $`s_h\le s_2(\max_j d_j/D)^{h-2}`$. Every nondisjoint graph has $`v>2c`$. The factorial moments thus give a Poisson limit, and acceptance tends to **$`\exp(-\sqrt{2/\pi}\lambda)`$**. Redrawing the frames independently each shot would instead erase all information under Haar averaging.

For background see John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), 2018, §§2.3, 7.1–7.2. Track the permutation action on repeated qubits separately from the permutation of ports. Only the latter is the unknown wiring.

[Overview](../README.md)

[Companion analysis in Bell-Wiring-Reliability](https://github.com/GoGoKo699/Bell-Wiring-Reliability/blob/main/science/fixed-frame-wiring.md). Use the alternating vector of each permutation Gram matrix to bound the whole filter. Compare the product with direct label matching.

[Reproduce the finite checks](../verification/check_fixed_frame_wiring.py). The calculation tests examples and constants. The asymptotic conclusions use the proof above.
