# One-way communication with coherent storage

Can local storage across shots recover the wiring faster at weak visibility? In the one-way model, it cannot improve the shot order. For any fixed balanced cut of the ports, each side may jointly process all of its port streams, with unrestricted quantum storage and local ancillas. One side sends classical data to the other, which returns the wiring. The direction and the cut are fixed before receiving the specimens. No quantum communication, return message, or supplied entanglement crosses the cut. Shared classical randomness is allowed.

With the [same source and error criterion](model.md), the one-way minimax shot count is

```math
\Theta\!\left(d\,\theta^{-2}\log\frac{m}{\delta}\right),
\qquad m\ge4,\quad d\ge2,\quad 0\lt\theta\le1,\quad 0\lt\delta\le1/4.
```

The [common-basis receiver](receiver.md#a-port-local-receiver) attains this order for all matchings. The converse uses only matchings whose links all cross the cut. It therefore also applies when the learner is told that all links cross. Each shot uses the same $`m`$ native specimens in either access model.

## Conditioning on the sending side

Let $`A`$ be the sending side and $`B`$ the receiving side. For $`T`$ shots, each side has $`R=mT/2`$ registers of dimension $`d`$. Write $`\tau=I/d`$ and let $`Q`$ be the law of the same receiver given the null state $`\tau^{\otimes 2R}`$. For a fixed cross-cut matching $`M`$, let $`P_M`$ be its true outcome law.

Because $`A`$ receives no message from $`B`$, all of its processing can be described by one POVM $`\{A_y\}`$ on its registers. The sender's outcome law is $`\mathrm{Tr}(A_y)/d^R`$ for every cross-cut matching and for the null. The recipient can use an arbitrary joint POVM conditioned on $`y`$. Shared randomness can be retained as part of the transcript, then each of these observations applies conditionally on the seed.

A matched pair can be written as $`(1-\alpha)\tau^{\otimes 2}+\alpha F/d`$, where $`\alpha=\theta/(d+1)`$. The identity $`\mathrm{Tr}_A[(X\otimes I)F]=X`$, in the common basis, gives the normalized conditional state

```math
\mathcal D_\alpha(X)=(1-\alpha)\mathrm{Tr}(X)\tau+\alpha X.
```

For the full source, set $`\sigma_y=A_y/\mathrm{Tr}(A_y)`$ for every nonzero effect. Up to the permutation of receiver registers specified by $`M`$, side $`B`$ receives $`\mathcal D_\alpha^{\otimes R}(\sigma_y)`$. Under the null it receives $`\tau^{\otimes R}`$. The normalized effect $`\sigma_y`$ may be entangled across all $`R`$ sender registers.

## Exact divergence costs against the null

Use natural logarithms and write $`D(\rho,\omega)=\mathrm{Tr}[\rho(\log\rho-\log\omega)]`$ for quantum relative entropy. Write $`D_{\rm Ber}(u,v)`$ for the relative entropy from the Bernoulli law of mean $`u`$ to that of mean $`v`$. For the choice

```math
q_0=1/d,\qquad q_1=(1-\alpha)/d+\alpha,
```

the one-way outcome laws satisfy

```math
D(P_M,Q)\le R D_{\rm Ber}(q_1,q_0),\qquad
D(Q,P_M)\le R D_{\rm Ber}(q_0,q_1).
```

The common-basis measurement attains both inequalities for each fixed matching against the null. The full basis record is permitted and, when the fixed matching is used to evaluate the likelihood, the matched-pair collision indicators are sufficient. The unknown-matching theorem below uses this exact null comparison as an information bound.

To prove the inequalities it is enough to bound the divergences for any output $`\mathcal D_\alpha^{\otimes R}(\sigma)`$ versus $`\tau^{\otimes R}`$. The relative entropy of the joint classical and quantum record before the receiver's final readout equals the sender-weighted average of these divergences. The matching permutation leaves the null invariant, and measurement cannot increase relative entropy.

### Forward divergence

At $`\alpha=1/(d+1)`$, the depolarizing channel measures the Haar rank-one POVM and prepares its corresponding pure state. Indeed, the Haar second moment gives

```math
d\int \langle\psi|X|\psi\rangle |\psi\rangle\langle\psi|\,d\psi
=\frac{\mathrm{Tr}(X)I+X}{d+1}.
```

The allowed values of $`\alpha`$ mix that map with replacement by $`\tau`$, so the channel is entanglement breaking throughout the model.

For the induction, separate one register, called $`C`$, from the other $`R-1`$, called $`L`$. Write $`X=(\mathrm{id}_C\otimes\mathcal D_\alpha^{\otimes(R-1)})(\sigma)`$ and $`B_L=\mathrm{Tr}_C X`$. Because the channels on $`L`$ are entanglement breaking, $`X`$ is separable across $`C:L`$. Write it as $`\sum_i p_i\chi_i\otimes\zeta_i`$. After applying the last channel, the output $`Y`$ is $`\sum_i p_i\mathcal D_\alpha(\chi_i)\otimes\zeta_i`$ with marginal $`B_L`$ on $`L`$.

Using von Neumann entropy $`S`$, the forward divergence decomposes as

```math
D(Y,\tau^{\otimes R})=
D(B_L,\tau^{\otimes (R-1)})+\log d-S(C\mid L)_Y .
```

Concavity of conditional entropy gives $`S(C\mid L)_Y\ge\sum_i p_i S(\mathcal D_\alpha(\chi_i))`$. Entropy concavity and unitary covariance give a common minimum of $`S(\mathcal D_\alpha(\chi_i))`$ on pure inputs. Each such output has one eigenvalue $`q_1`$ and $`d-1`$ eigenvalues equal to $`(1-q_1)/(d-1)`$. Its divergence from $`\tau`$ is $`D_{\rm Ber}(q_1,q_0)`$. The displayed decomposition adds at most this amount at each induction step, including the one-register base case.

### Reverse divergence

Use the same $`X,B_L,Y`$. Separability of $`X`$ implies $`0\preceq X\preceq I_C\otimes B_L`$, because each $`\chi_i`$ is a density operator. The marginal $`B_L`$ is strictly positive, since the all-replacement term of its depolarizing channels has positive weight. Define

```math
K=\tau\otimes B_L,\qquad G=K^{-1/2}XK^{-1/2}.
```

Then $`0\preceq G\preceq dI`$. Also $`\mathrm{Tr}_C X=B_L`$ gives $`\mathrm{Tr}G=d^R`$. Write $`\mathrm{tr}_R= d^{-R}\mathrm{Tr}`$. Since $`Y=K^{1/2}[I+\alpha(G-I)]K^{1/2}`$, multiplicativity of determinants gives

```math
D(\tau^{\otimes R},Y)=D(\tau^{\otimes(R-1)},B_L)
  +\mathrm{tr}_R[-\log(I+\alpha(G-I))].
```

The trace of the logarithm equals the log determinant even when $`K`$ and $`G`$ fail to commute. The convex function $`x\mapsto-\log(1+\alpha(x-1))`$ lies below its chord from $`0`$ to $`d`$. Applying the chord to the eigenvalues of $`G`$, whose mean is one, gives

```math
\mathrm{tr}_R[-\log(I+\alpha(G-I))]
 \le -\left(1-\frac1d\right)\log(1-\alpha)
      -\frac1d\log(1+\alpha(d-1))
 =D_{\rm Ber}(q_0,q_1).
```

For the one-register base, take $`K=\tau`$ and $`G=d\sigma`$. Induction proves the reverse bound. Both directional bounds are attained by pure product inputs of the conditional channel, as produced by a rank-one product basis measurement on side $`A`$. In the reverse bound, the spectrum of $`G`$ then lies at the two chord endpoints.

[King](https://arxiv.org/abs/quant-ph/0204172) proves general minimum-output-entropy additivity for the depolarizing channel. [Song et al.](https://arxiv.org/abs/2609.37240) prove the more general shifted log-determinant ordering, which also gives the reverse inequality at zero shift here. The two arguments above use the entanglement-breaking regime of the supplied states to give direct proofs. The wiring law uses the two inequalities for different parts of the recovery problem.

## Exact wiring at fixed confidence and at high confidence

Put $`k=m/2`$. The balanced cut admits $`k!`$ cross-cut matchings. Draw one uniformly and compare the observed transcript with the common null. The average forward divergence upper-bounds the transcript's mutual information with the matching. With $`h(\delta)=-\delta\log\delta-(1-\delta)\log(1-\delta)`$, Fano's inequality gives

```math
R D_{\rm Ber}(q_1,q_0)\ge
\log(k!)-h(\delta)-\delta\log(k!-1).
```

For $`k=2`$ the right-hand side is at least $`\log 2-h(1/4)\gt0`$. Uniformly for $`k\ge2`$ it is $`\Omega(m\log m)`$. The Bernoulli divergence is $`O(\theta^2/d)`$, because $`q_1-q_0\le\theta/d`$, $`q_0=1/d`$ and $`1-q_1\ge1/3`$. This gives $`T=\Omega(d\,\theta^{-2}\log m)`$.

For high confidence, take two cross-cut matchings that differ only on four ports, with two ports on either side. The common outside links are separable and independent of the quartet. Their states can be simulated from shared randomness and local preparation, without any reverse message. A one-way receiver on the full system therefore induces a one-way receiver on the quartet; its classical communication may include the independent seed. Compare the two quartet outcome laws with the common null on the quartet. Their correct-output events $`C_0,C_1`$ are disjoint, so $`Q(C_b)\le1/2`$ for at least one $`b`$. The true law $`P_b`$ has $`P_b(C_b^c)\le\delta`$. Binary data processing gives

```math
\tfrac12\log(1/\delta)-\log 2
 \le D(Q,P_b)
 \le 2T D_{\rm Ber}(q_0,q_1).
```

The reverse Bernoulli divergence is also $`O(\theta^2/d)`$ using $`q_1\ge 1/d`$ and $`1-q_1\ge1/3`$. This yields $`T=\Omega(d\,\theta^{-2}\log(1/\delta))`$ for $`\delta\le1/16`$. The fixed-confidence bound covers $`1/16\lt\delta\le1/4`$. Taking the larger of the two lower bounds gives their sum to within a constant factor.

The [full port-local model](bounds.md#temporal-memory-within-every-port) allows messages in both directions while each port processes its own stream. The one-way theorem allows joint quantum processing on either side of the fixed cut and constrains the direction of classical communication across it. A port-local protocol that improves the weak-visibility scaling must send messages in both directions across the hard cut.

With messages in both directions the first side's operations can depend on the second side's observations. The [feedback theorem](feedback.md) instead factors the effects of complete records over coherent blocks. It recovers the same shot order when the block lengths are bounded on one side.
