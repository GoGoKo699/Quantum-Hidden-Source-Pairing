# Hidden port bases cost a quadratic factor

Two ports that share a source may present the same preparation in different bases. A comparison within a single shot can then be completely uninformative on average. Across shots, their joint spectrum still carries evidence of the link.

## Four ports, three possible matchings

Keep the fresh emissions and independent links of the [snapshot model](model.md), with known $`d\ge2`$ and $`0\lt\theta\le1`$. After preparation, port $`i`$ applies a fixed, unknown unitary $`U_i`$ to its register every shot. No training signals are provided. The goal is to output the matching with probability at least $`3/4`$ for every matching and every choice of bases. Arbitrary joint measurements are allowed.

The optimal number of shots is **$`\Theta(d^2/\theta^2)`$**. The [aligned comparison](receiver.md) takes $`\Theta(1/\theta^2)`$ shots at four ports. No entangled source is required for either result.

Write $`D=d^2`$ and let $`S`$ swap the two registers of a candidate pair. By the invariance of $`S`$ under common rotations, a matched pair has state

```math
\rho_U=\frac{I}{D}+\frac{\theta}{d(d+1)}
\left(S_U-\frac{I}{d}\right),\qquad
S_U=(I\otimes U)S(I\otimes U^\dagger),
```

for the relative unitary $`U=U_jU_i^\dagger`$. Unmatched pairs have state $`I/D`$. The two possible purity values are $`1/D`$ and $`1/D+g`$, where

```math
g=\frac{\theta^2(d-1)}{D(d+1)}\ge\frac{\theta^2}{3D}.
```

This follows by squaring and using $`S_U^2=I`$ and $`\mathrm{Tr}(S_U)=d`$.

## A measurement across shots

Use three independent batches to compare port 1 with ports 2, 3 and 4. Each comparison sees $`t`$ copies of its own pair state $`\rho`$. Measure the Hermitian average of all whole-pair swaps between shots,

```math
W=\binom t2^{-1}\sum_{a\lt b}S_{ab}^{\rm shots}.
```

This is one spectral measurement. Measuring a randomly chosen single swap has a different variance. The construction is a specialization of the transposition method in [O'Donnell and Wright, Quantum Spectrum Testing](https://arxiv.org/abs/1501.05028).

Write $`p_j=\mathrm{Tr}(\rho^j)`$. The mean is $`p_2`$. Products of two disjoint swaps have expectation $`p_2^2`$, a shared index gives a three-cycle of expectation $`p_3`$ and repeating an identical pair gives 1. These identities follow by summing tensor indices in an eigenbasis of the state. Each transposition has $`2(t-2)`$ neighbors sharing one index. Thus

```math
\mathrm{Var}(W)=
\frac{1-p_2^2+2(t-2)(p_3-p_2^2)}{\binom t2}
\le \frac{4}{t^2}+\frac{8g}{Dt}.
```

For the last inequality, $`p_3-p_2^2`$ is the variance of a random eigenvalue drawn with probabilities equal to the eigenvalues. Center it instead at $`1/D`$ and use $`\|\rho\|_\infty\le 2/D`$ and $`\mathrm{Tr}[(\rho-I/D)^2]\le g`$.

Threshold at $`1/D+g/2`$. By Chebyshev, the error probability on one comparison is at most $`16/(t^2g^2)+32/(Dtg)`$. For $`t=\lceil 1000D/\theta^2\rceil`$ this is below $`1/12`$. With probability at least $`3/4`$ the unique reported partner is correct, determining the other pair as well. Resolve ambiguous results by a fixed rule. Three batches use $`3t`$ shots, four specimens per shot, and coherent processing across up to $`2t`$ registers of individual dimension $`d`$. This is a shot bound with unrestricted joint operations.

## A prior supported on the actual source family

A general lower bound for testing mixedness would permit states outside this family. Instead choose between two distinct matchings equally. For each link independently, set one port to the identity and the other to a Haar unitary, drawn **once**. A true link over $`T`$ shots has averaged state $`A_T=\mathbb E_U\rho_U^{\otimes T}`$. These priors are admissible fixed bases, mixed only to bound the worst case.

For independent relative frames $`U,V`$ one has $`\mathrm{Tr}(S_U S_V)=|\mathrm{Tr}(U^\dagger V)|^2`$ by commuting the swaps through the local factors. Hence

```math
D^T\mathrm{Tr}(A_T^2)=
\mathbb E\left[1+a(X-1)\right]^T,\qquad
a=\frac{\theta^2}{(d+1)^2},\quad X=|\mathrm{Tr}(U^\dagger V)|^2 .
```

For integer $`j\ge0`$, $`\mathbb E X^j\le j!`$. Indeed $`(\mathrm{Tr} U)^j`$ is the character of the tensor power representation. Its squared character integral is the rank of the Haar projection onto the commutant on operators, since conjugation has character equal to the squared character modulus. By Schur–Weyl duality the commutant is spanned by the $`j!`$ tensor permutations, with possible dependencies when $`j\gt d`$. This also proves $`\mathbb E X=1`$.

For $`Ta\lt1`$ use $`1+a(X-1)\le 1+aX`$ and expand. Since $`\binom Tj j!\le T^j`$,

```math
D^T\mathrm{Tr}(A_T^2)\le(1-Ta)^{-1}.
```

The matching mixture $`\sigma`$ is two independent copies of $`A_T`$ up to relabeling. With $`\omega=I/D^{2T}`$, the Hilbert–Schmidt bound on trace norm gives

```math
\frac12\|\sigma-\omega\|_1
\le\frac12\sqrt{D^{2T}\mathrm{Tr}(\sigma^2)-1}
\le\frac12\sqrt{(1-Ta)^{-2}-1}.
```

When $`Ta\le1/20`$, the trace distance between the two matching mixtures is below $`1/2`$ by the triangle inequality. The optimal equiprobable binary success is then below $`3/4`$. Any uniformly successful wiring rule would also solve this binary problem by declaring the first hypothesis when its matching is returned, a contradiction. This proves the lower order even with unrestricted measurements on every port.

## The importance of a persistent frame

Refreshing the rotations independently at every shot would average each pair exactly to $`I/D`$ before taking the tensor product. Recovery would become impossible. Keeping the rotation fixed preserves correlations between shots despite independently refreshed preparations. The [paired-demonstration comparison](../references/RELATED_WORK.md#paired-quantum-demonstrations) discusses a different goal, learning the transformation with known demonstrations. Neither estimation of the bases nor many copies of the same latent state are required here.

The [NumPy check](../verification/check_extension.py) tests the overlap and constructs the three-shot observable directly, including its noncommuting cross terms.
