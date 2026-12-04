# Verification

Run the finite-instance checks from the repository root with Python 3. Both scripts use only the standard library.

```sh
python3 verification/check_pairing.py
python3 verification/check_one_way.py
```

The first script represents small matrices as rational linear combinations of permutation operators. It checks that the source has trace one, confirms the exchange and common-basis collision probabilities for true and false links, and verifies the fixed-cut partial transpose identity entry by entry. The two quartet matchings and visibility values $`1/20`$, $`3/10`$, and $`1`$ are checked at local dimensions two and three.

For the [coherent receiver](../science/receiver.md), the script verifies a two-shot spectral threshold against a binomial tail and checks that all six noiseless link tests in the four-port example are projectors. With two shots, true links $`(1,2)`$ and $`(3,4)`$, and lexicographic edge order, the probability of a completely correct threshold record is exactly

```math
\frac{20537}{589824} \approx 0.0348188612.
```

The two-shot instance checks the sequential state-update calculation. The larger four-port guarantee comes from Gao's bound. Twenty-one noiseless shots give probability of failure at most $`16(3/4)^{21}\lt 0.05`$.

The [one-way](../science/one-way.md) check contracts a complex two-register effect with both cross-cut quartet matchings. It uses rational source coefficients and checks the conditional state, its normalization, and the receiving-port permutation in 12 cases. It also tests both divergences on 2,020 two-use Schmidt inputs over five dimensions and four visibilities and reproduces the pure-product equality numerically. The finite sweep supports the stated formulas. The induction in the scientific account establishes the general bounds.
