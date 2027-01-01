# How long must hidden port frames persist?

**For four ports with fresh unknown rotations every b shots, b≥2, recovery costs order max(d²/θ²,d⁴/((b−1)θ⁴)) shots and single-shot refresh makes recovery impossible.**

Use the [four-port separable snapshot source](extension.md), d ≥ 2, known 0 < θ ≤ 1, and demand success at least 3/4 for every matching and collection of port rotations. Divide the shots into known consecutive blocks of length b, truncating the last. Each port rotation is fixed within a block and arbitrary between blocks. Emissions are fresh, with no calibration probes. Permit a joint receiver across all registers. Rotations are fixed in advance. Only the number of supplied shots is priced.

Write D = d² and a = θ²/(d+1)². The crossover occurs at b of order 1/a. One shared frame over the full experiment recovers the [fixed-frame law](extension.md). Short stable intervals allow second-moment evidence to accumulate even though a single shot cannot identify a link.

## A comparison within each stable frame

Test each of the three possible partners of port one using separate shots. In t ≥ 2 shots in one frame measure the average of all transpositions of whole candidate pairs, as in the [purity measurement](extension.md). This is one spectral measurement, implemented coherently on the t copies. The mean is 1/D on a false link and 1/D+g on a true link, where

> g = θ²(d−1)/(D(d+1)) = a(1−1/D).

The variance is at most 4/t² + 8g/(Dt), independently of the bases. Choose t = min(b,⌈1/a⌉). Then tg is bounded, making the variance O(1/t²). Average a sufficiently large constant times 1/(tg)² independent groups per candidate, rounded up. Threshold at 1/D+g/2. Chebyshev bounds each error by 1/12, so identifying the unique partner succeeds as required.

Use complete t-shot groups inside each frame, assigning them to tests sequentially. Skip any final remainder shorter than t at each boundary. Since at least half each complete block is usable and processing may stop immediately after the last group, this uses O(1/(ta²)) shots. No physical basis alignment across groups is needed.

## A converse that retains the centering

Give two distinct matchings equal prior. Within each link and block draw an independent Haar relative unitary. This is an allowed mixture of fixed instances. The [character calculation](extension.md) gives the normalized purity of a link averaged over a k-shot block as

> Mₖ = E[1 + a(X−1)]^k, X = |trace U|²,

where U is Haar in dimension d, E X = 1 and E X^j ≤ j! for positive integers j. In particular M₁ = 1. The one-shot block is maximally mixed and a stream of such blocks contains no matching information.

The linear term cancels. For ka ≤ 1/4 expand the remaining terms using E|X−1|^j ≤ 2^j j!. Summing a geometric series gives Mₖ ≤ 1 + 8(ka)². The two independent links multiply this quantity twice per block. For T shots with block lengths kᵢ, the resulting normalized matching purity is at most

> exp(16a² Σᵢ kᵢ²) ≤ exp(16a² T min(T,b)).

If T is less than a small constant times max(1/a,1/(ba²)), every kᵢa ≤ 1/4 and the exponent is small. Indeed when b ≥ 1/a use T², and otherwise use bT and kᵢ ≤ min(T,b), with kᵢa ≤ √(bTa²). Trace distance from the fully mixed state is at most half the square root of normalized purity minus one, with the subtraction inside the root. By the triangle inequality the two matching mixtures are then at distance below 1/2. Binary success cannot reach 3/4. Since b and b−1 differ by at most a factor two here, the bounds match the stated law.

## A reproducible check

Count intersecting ordered transposition pairs directly. Expand the two-shot character moment using the identity and swap in the commutant. Run `python3 verification/check_changing_bases.py` from the repository root with Python 3.10 or later. The last line should be `OK`. The finite calculation illustrates the mechanism. The proof above supplies the general guarantee.

[Project overview](../README.md) · [Check the computation](../verification/check_changing_bases.py)
