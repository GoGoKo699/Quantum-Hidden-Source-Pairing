# Learn the wiring from four ports

Imagine four labeled output ports. Two share one source and the other two share another, but you have no map of their connections. In each shot, each source chooses a new random pure state and prepares it twice, once for each of its ports. You receive four registers at known positions. The source’s choices are hidden. Your task is to identify the two links.

## A hidden label that survives a fresh draw

For this example, let the actual links be $`12`$ and $`34`$. The state at port 1 changes every shot. Its averaged density operator is $`I/d`$, where $`d`$ is the dimension of a register. The same holds at every other port. A separate stream from port 1 therefore carries no information about its partner.

The same-shot pair $`12`$ retains a relationship. Conditioned on a draw $`\lvert\psi\rangle`$, the two registers are in $`\lvert\psi\rangle\otimes\lvert\psi\rangle`$. Their order can be exchanged with no change in the vector. The operator $`F`$ that exchanges the register contents sends $`\lvert a\rangle\lvert b\rangle`$ to $`\lvert b\rangle\lvert a\rangle`$. The projectors $`P_+=(I+F)/2`$ and $`P_-=(I-F)/2`$ resolve its two eigenvalues.

Each hidden draw is independent of the draws on other links and shots. With isotropic draws, averaging the pair on a true link gives the normalized symmetric projector $`2P_+/[d(d+1)]`$. For a false link such as $`13`$, the states on the two ports are independent, so its average is $`I/d^2`$. A randomly chosen pair of independent pure states may still give the symmetric outcome. The probability is the fraction of the total pair Hilbert space belonging to that subspace.

## Read the links with a shared batch

Take one qubit at each port, so $`d=2`$. The symmetric subspace has dimension three, spanned by $`\lvert00\rangle`$, $`\lvert11\rangle`$, and $`(\lvert01\rangle+\lvert10\rangle)/\sqrt{2}`$. The antisymmetric subspace has dimension one. The noiseless experiment gives the following single-shot probabilities.

| Candidate pair | Probability of symmetric exchange | Probability of matching computational-basis outcomes |
|---|---:|---:|
| $`12`$ or $`34`$ | $`1`$ | $`2/3`$ |
| $`13,14,23,24`$ | $`3/4`$ | $`1/2`$ |

For instance, measuring the two true-link qubits locally in the computational basis checks for equality of two random outcomes. Two of the three symmetric basis vectors give equality, so the probability is $`2/3`$. The antisymmetric basis vector always gives unequal outcomes, as does the symmetric vector with one excitation. The exchange measurement separates the signs of those two superpositions.

A joint receiver buffers $`T`$ shots. For one candidate link it tests whether every corresponding pair is symmetric. In the buffered state, a true link passes certainly and a false link passes with probability $`(3/4)^T`$. The receiver makes only one projective decision per candidate. It computes the individual exchange signs coherently, copies the all-symmetric decision to an output qubit, and uncomputes the signs. That procedure leaves just the projected state on which the next candidate is tested.

The six decisions use the same data. For example, the tests for $`12`$ and $`13`$ act on shared registers, and their projectors need not commute. Gao’s quantum union bound controls the actual sequence by four times the sum of its original-state error probabilities. For this toy experiment, the probability of any wrong link decision is at most

```math
4\left(4\,(3/4)^T\right)=16(3/4)^T.
```

With $`T=21`$, this bound is about $`0.0381`$. Thus 21 snapshots, or 84 emitted qubits in this example, suffice for a guaranteed success probability of at least $`0.95`$. This is a sufficient count from the bound. The projective receiver and resource counts are detailed in the [receiver chapter](../science/receiver.md).

## Why a wider port changes the comparison

Keep the same wiring and make each register larger. In one shot, the symmetry outcome on an unrelated pair then has probability $`(d+1)/(2d)`$ and approaches $`1/2`$ as $`d`$ grows. A true link continues to pass the noiseless exchange test with probability one.

For common-basis measurements, unrelated ports agree with probability $`1/d`$. True partners agree with probability $`2/(d+1)`$, which also becomes small. The local learner needs enough of these rare equality events to distinguish the two rates. The [shot lower bounds](../science/bounds.md) explain why even local quantum memory across all shots and unlimited classical communication cannot remove the factor $`d`$ at fixed positive visibility. The argument turns independent four-port groups into independent hidden wiring bits and bounds how often the receiver can learn each bit.

## If the source sometimes misses a shared draw

Visibility $`\theta`$ is the probability of using the shared draw on a true link. At $`\theta=1/2`$ in the qubit example, a true link passes the exchange test in a single shot with probability $`7/8`$ and a false link with probability $`3/4`$. Looking for exchange symmetry in *every* shot would eventually reject true links too. The receiver instead coherently compares the fraction of symmetric outcomes to the midpoint $`13/16`$. More shots are needed to resolve this narrower gap.

For known $`0\lt \theta\le1`$ and failure allowance $`0\lt \delta\le1/4`$, the joint optimum scales as $`\theta^{-2}\log(m/\delta)`$. The optimum for effects separable over individual specimens has an extra factor $`d`$. The same sharp order holds across a balanced cut when each side can jointly process its port streams, and only one side can send classical data. The two-way port-local model permits coherent processing over all shots at any one port. It retains the factor $`d`$ at fixed positive visibility. Its optimum weak-visibility dependence remains open.

For the one-way example, put ports 1 and 3 on the sending side, with ports 2 and 4 on the receiving side. Both $`12,34`$ and $`14,23`$ are possible matchings. Either way the first side sees maximally mixed registers. A basis outcome zero on port 1 gives its true partner the one-qubit state $`(1-\alpha)I/2+\alpha|0\rangle\langle0|`$, with $`\alpha=\theta/3`$. At $`\theta=1/2`$ the partner's probability of also reading zero is $`7/12`$. A false partner reads zero with probability $`1/2`$. The [one-way proof](../science/one-way.md) starts with the same conditional channel for a joint sender measurement across all registers and bounds how much evidence its output can give.

## Two shots with feedback

Keep ports 1 and 3 on one side. Now allow both sides to send classical messages. Let ports 2 and 4 store everything, but require each of ports 1 and 3 to reset after two consecutive shots. The [feedback theorem](../science/feedback.md) gives the same order of shots as with one-way messages. Does the receiver therefore see exactly the same evidence as a record of common-basis collisions?

Consider just the true link $`12`$ in two shots. Let port 1 measure its two time registers in a Bell basis. Port 2 makes the same measurement locally. Take the event that both obtained $`(|00\rangle+|11\rangle)/\sqrt2`$. Under independent draws it has probability $`1/16`$. Swapping the two ports in just one shot gives expectation $`1/2`$ in the product of these Bell vectors. Swapping both shots leaves the vectors unchanged.

Put $`x=\theta/3`$. The visibility-dependent probability divided by $`1/16`$ is consequently

```math
(1-x)^2-(1-x)(1+x)+(1+x)^2
=1+3x^2 .
```

The middle coefficient is negative. Any fixed randomized rule acting on the two collision bits would give a nonnegative coefficient there, since the two records with one collision have likelihood ratio $`(1-x)(1+x)`$. The three polynomials are independent, so the rule cannot work for the whole visibility range. This example gives the [shortest cycle](../science/feedback.md#why-a-cycle-changes-the-simulation). To bound the shot cost, switch on visibility in odd shots first and even shots second. At each step every reset block on the restricted side touches at most one changing edge.

The advantage is in the number of supplied snapshots. The joint implementation needs coherent storage and exchanges between ports. The [Watrous bridge](WATROUS_BRIDGE.md) prepares the mathematical tools and the [milestone map](MILESTONES.md) follows the proof and the access comparison in detail.
