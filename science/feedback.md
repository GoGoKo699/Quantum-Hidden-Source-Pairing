# Feedback with repeated memory resets

Can one laboratory compensate for the other’s short quantum memory by keeping every specimen and sending back advice? For the [hidden matching](model.md), any fixed limit on the number of consecutive shots in each coherent block leaves the full common-basis shot cost in place. There is a finer distinction. Some arrangements of the blocks permit an exact classical simulation at fixed wiring. Even two shots can break that simulation without improving the asymptotic shot order.

## Shot theorem

Split the $`m`$ ports into two equal sides before collecting data. Allow unlimited classical records, shared randomness and messages in both directions. One side can process its entire input jointly. On the other, each port processes disjoint blocks of at most $`b`$ consecutive shots. The port can choose when to close a block adaptively. Only classical data can pass from a closed block to later blocks or between these ports. There is no supplied entanglement or quantum communication between separate processors. In particular a small register updated coherently across the whole stream would violate the block condition.

For every fixed positive integer $`b`$, the minimax number of shots is

```math
T_{\star}=\Theta_b\!\left(\frac{d}{\theta^2}\log\frac{m}{\delta}\right).
```

This is uniform in even $`m\ge4`$, $`d\ge2`$, known $`0\lt\theta\le1`$ and target failure $`0\lt\delta\le1/4`$. The [common-basis receiver](receiver.md#a-port-local-receiver) attains the upper bound on all matchings. The lower bound holds even with the promise that every pair crosses the cut. It also holds if the blocks at each restricted port are fixed sets of at most $`b`$ shots in arbitrary time order.

For example, with four ports, $`\theta=1/\sqrt d`$ and fixed confidence, the joint receiver needs order $`d`$ shots. The general [partial-transpose argument](bounds.md#temporal-memory-within-every-port) gives a lower bound of order $`d^{3/2}`$ shots across the cut. With bounded blocks on one side the correct order is $`d^2`$. The optimum for unrestricted quantum storage on both sides with feedback remains open.

## A graph for the complete record

Fix a cross-cut matching $`M`$. Each matched pair in each shot gives a separate edge. There are $`R=mT/2`$ edges. Make each coherent block a vertex and draw each edge between the blocks containing its endpoints. The unlimited side may be a single vertex. Two edges between the same vertices count as a cycle of length two.

For each refined measurement outcome $`y`$, require a product of positive effects over its vertices. The graph may depend on the record. Indeed, fixing all messages and private instrument outcomes fixes the operations applied in each block. The resulting probabilities use one positive effect per block, even if the operations in different blocks interleave. The absence of any quantum connection between blocks is essential. Coarsening this record is allowed. The proof also covers effects that are sums of such products by refining each sum. For general records use densities with respect to the trace measure and replace sums by integrals. For the finite matching decision, closure under limits follows by continuity of decision probabilities.

We need a coloring of the edges by $`a`$ colors such that each color alone forms a forest. For a given $`M`$ the coloring must work **simultaneously for all refined records**. For fixed blocks one can use the graph’s arboricity, the minimum number of forests partitioning its edges. For adaptive blocks in the theorem, color by shot number modulo $`b`$. Every restricted vertex then has degree at most one in each color. For fixed nonconsecutive blocks, use position within the restricted block as color.

We will prove the following bound with an absolute constant for any such coloring available for each cross-cut matching, even if $`a`$ grows.

```math
T=\Omega\!\left(
\max\left\{\frac1{\theta^2},\frac d\theta,
\frac{d}{a\theta^2}\right\}
\log\frac m\delta\right).
```

Taking $`a=b`$ yields the shot theorem. The two steps are an exact simulation on one forest and a comparison of outcome laws that changes one forest at a time.

## Exact simulation on a forest

Fix the wiring and the entire measurement, including its tuning. If every refined graph is a forest, the transcript can be generated from $`R`$ independent common-basis collision bits, using a randomized map independent of visibility. This map can depend on $`M`$. It bounds evidence against a null for each wiring separately. The learner still has to infer those partners from the record.

Let $`Q`$ be the outcome law with maximally mixed inputs. Write $`E_y`$ for a nonzero refined effect and $`\sigma_y=E_y/\mathrm{Tr}(E_y)`$. Then $`Q(y)=\mathrm{Tr}(E_y)/d^{2R}`$. For $`z\in\{0,1\}^R`$ define

```math
W_1=F,\qquad W_0=I-F,\qquad
w_y(z)=\mathrm{Tr}\!\left[\sigma_y\bigotimes_e W_{z_e}\right].
```

These weights sum to one since $`W_0+W_1=I`$. To prove positivity, root each tree and eliminate its leaves. A positive matrix $`X`$ at the leaf end sends one of the following matrices to the opposite end by partial trace.

```math
\mathrm{Tr}_1[(X\otimes I)W_i]=
\begin{cases}
X & i=1,\\
\mathrm{Tr}(X)I-X & i=0 .
\end{cases}
```

Both are positive. At the next vertex, contract the incoming matrices with its local density operator and trace the incoming registers. Equivalently, sandwich the density by the square root of their tensor product before tracing. This gives a positive matrix on the remaining edge, or a nonnegative scalar at the root. The argument allows entanglement within any vertex. It works despite the negative eigenvalues of exchange itself.

Completeness gives $`\sum_y Q(y)\sigma_y=I/d^{2R}`$. Thus $`Q(y)w_y(z)`$ is a joint law whose bit marginal $`\mu_0`$ consists of independent Bernoulli trials with probability $`q_0=\mathrm{Tr}(F)/d^2=1/d`$. With $`\alpha=\theta/(d+1)`$, put

```math
\ell(i)=1-\alpha+d\alpha i,\qquad
d^2\rho_\theta=\ell(0)W_0+\ell(1)W_1 .
```

The true record has likelihood $`P_\theta(y)/Q(y)=\sum_z w_y(z)\prod_e\ell(z_e)`$. Multiplying $`\mu_0(z)`$ by the same product gives the independent collision law $`\mu_\theta`$ with $`q_1=q_0\ell(1)`$, exactly the [matched coincidence probability](model.md#match-and-non-match-readouts). The required conditional law of the transcript given the bits is

```math
K(y\mid z)=Q(y)w_y(z)/\mu_0(z).
```

In particular, both relative entropies against the null are bounded by the corresponding collision divergences. As in the [one-way theorem](one-way.md), the complete common-basis record attains both bounds.

## Why a cycle changes the simulation

Fix a cross-cut wiring and a partition into local blocks. Every allowed block measurement admits such a simulation over a visibility interval of positive length **if and only if the graph is a forest**. To prove necessity it suffices to find one event in one measurement for each graph containing a cycle.

Choose a cycle of even length $`L\ge2`$. At each cycle vertex project its two incident cycle registers onto $`d^{-1/2}\sum_i|i,i\rangle`$. On every other edge project the two ends onto distinct basis states. Take the event that every projection accepts. These are local block tests. In its normalized effect, off-cycle edges force $`z_e=0`$ since the endpoint states are orthogonal.

For a set $`S`$ of cycle edges, let $`r_S`$ be the expectation of swapping just those edges in this effect. If $`S`$ is proper, its nontrivial components are paths. Each end has a maximally mixed marginal on the path edge. Removing it multiplies the contraction by $`1/d`$ and leaves the next marginal maximally mixed. Hence $`r_S=d^{-|S|}`$. Swapping all cycle edges sends each side’s pairing of registers to the other side. The two alternating pairings on one side have overlap $`d^{1-L/2}`$, since the equalities around the cycle leave one free index and the normalization contributes $`d^{-L/2}`$. Both sides contribute, giving $`r_{\rm all}=d^{2-L}`$. This includes two parallel edges, where the full swap preserves the state.

Expand the event likelihood in $`\ell(1)^k\ell(0)^{R-k}`$. Each assignment with exactly one zero on the cycle has weight

```math
d^{1-L}-d^{2-L}\lt0.
```

Their sum is the coefficient at $`k=L-1`$. The basis functions are linearly independent on any such interval, by division by $`\ell(0)^R`$ and variation of the ratio $`\ell(1)/\ell(0)`$. A visibility-independent randomized map from collision bits would give only nonnegative coefficients. Thus this event rules out the universal simulation. The argument concerns a single map over the whole interval. It leaves open whether the event helps in any particular two-point test.

## Switching on one color at a time

Use the same receiver throughout. Let $`P_0`$ be the null and $`P_j`$ the law with visibility $`\theta`$ on the first $`j`$ colors and zero elsewhere. Write $`r_j`$ for the size of color $`j`$. From $`P_{j-1}`$ to $`P_j`$ only one forest changes.

Each unchanged link has the same separable state in both experiments. Condition on its product-state decomposition and contract those local states into each vertex’s effects. For each choice of the classical labels the remaining effects still sum to identity, and still factor by vertex. The active graph is a forest. The label distribution is common, so mixing these simulations gives a single randomized map for the two neighboring laws.

For $`t\ge1`$, the record likelihood ratio is the conditional expectation of the bit likelihood ratio $`Z`$ under the inactive bit law given the record. Apply Jensen’s inequality to the functions $`Z^{t+1}`$ and $`Z^{-t}`$ and use independence of the changing bits. This gives

```math
\begin{aligned}
\log\mathbb E_{P_j}(P_j/P_{j-1})^t
 &\le r_j\log\mathbb E_{q_0}\ell^{t+1},\\
\log\mathbb E_{P_{j-1}}(P_{j-1}/P_j)^t
 &\le r_j\log\mathbb E_{q_0}\ell^{-t}.
\end{aligned}
```

Here the right sides use one Bernoulli bit of mean $`q_0`$. Both likelihoods have common support since the two bit laws do. If $`t\theta\le1`$, both right sides are at most $`5r_jt(t+1)\theta^2/d`$. Indeed $`\ell`$ has mean one and variance $`(d-1)\theta^2/(d+1)^2`$. On $`1-\theta/3\le x\le1+\theta`$, the second derivatives of $`x^{t+1}`$ and $`x^{-t}`$ are bounded by $`t(t+1)e^{3/2}`$. Use $`\log(1+\theta)\le\theta`$ and $`-\log(1-\theta/3)\le\theta/2`$. Taylor expansion at one and $`\log u\le u-1`$ give the claim.

To combine the estimates use $`\mathbb E_P f\le D(P,Q)+\log\mathbb E_Q e^f`$, obtained by Jensen’s inequality after changing measure. Take $`P=P_a`$, $`Q=P_j`$, $`f=t\log(P_j/P_{j-1})`$. Splitting the log likelihood at $`P_j`$ yields

```math
\begin{aligned}
D(P_a,P_{j-1})
&\le (1+1/t)D(P_a,P_j)\\
&\quad+5r_j(t+1)\theta^2/d.
\end{aligned}
```

When $`a\theta\le1`$, set $`t=a`$ and iterate, using $`(1+1/a)^a\le e`$ and $`\sum_j r_j=R`$. Reversing the path uses the estimate with exponent $`-t`$ above. Thus

```math
\max\{D(P_a,P_0),D(P_0,P_a)\}
\le 10e\,aR\theta^2/d.
```

The same argument allows any common separable link states on additional edges held fixed throughout.

## From transcripts to the shot cost

For a uniform cross-cut matching, the expected forward divergence to the all-mixed reference bounds the matching information from above. As in the [one-way recovery proof](one-way.md#exact-wiring-at-fixed-confidence-and-at-high-confidence), Fano’s inequality with $`N=(m/2)!`$ gives a lower bound $`\log N-h(\delta)-\delta\log(N-1)`$, where $`h`$ is binary entropy in nats. This is of order $`m\log m`$ even at $`m=4`$, where the bound is at least $`\log2-h(1/4)\gt0`$.

For high confidence, choose two matchings differing only within a quartet of two ports per side. Keep the other links at their true common state. In a common reference law $`Q`$ replace just the quartet by maximally mixed registers. One of the two disjoint correct-output events has $`Q`$-probability at most half and true probability at least $`1-\delta`$. Binary data processing for that law $`P`$ gives

```math
\tfrac12\log(1/\delta)-\log2
\le D(Q,P)\le 20e\,aT\theta^2/d .
```

Only $`2T`$ links change. For $`\delta\le1/16`$ this comparison gives the logarithm of the inverse failure probability. For larger $`\delta`$ that logarithm is bounded and the matching count suffices. Taking the larger of the two lower bounds recovers their sum up to a factor of two. This gives the claimed $`d/(a\theta^2)`$ term when $`a\theta\le1`$. For $`a\theta\gt1`$ the existing $`d/\theta`$ lower bound is stronger. It applies because the effects are separable across the cut and therefore positive under partial transpose. The [joint lower bound](bounds.md#unrestricted-joint-readout) supplies the remaining term. This completes the proof.

[Four-port example](../learning/TUTORIAL.md#two-shots-with-feedback) · [Finite checks](../verification/README.md) · [Measurement comparisons](../references/RELATED_WORK.md#feedback-and-the-geometry-of-blocks)
