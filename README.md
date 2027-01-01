# Quantum Hidden Source Pairing

**Which two ports are fed by the same source?** Each shot supplies one quantum register at each labeled port. Connected ports sometimes receive the same random preparation. Preparations are redrawn independently on the next shot, and each port viewed alone is maximally mixed. A joint receiver learns the entire wiring from separable snapshots.

The table gives the number of shots for even $`m\ge4`$ ports of dimension $`d\ge2`$, known visibility $`0\lt\theta\le1`$ and target failure probability $`0\lt\delta\le1/4`$. For $`n`$ qubits per port, $`d=2^n`$.

| Measurement access | Shots for exact recovery |
| --- | --- |
| Joint readout across ports and shots | $`\Theta(\theta^{-2}\log(m/\delta))`$ |
| Separable measurements over individual port-shot specimens | $`\Theta(d\,\theta^{-2}\log(m/\delta))`$ |
| [One-way classical communication](science/one-way.md) across a fixed balanced cut, with joint coherent processing within each side | $`\Theta(d\,\theta^{-2}\log(m/\delta))`$ |
| [Two-way classical communication with resets](science/feedback.md) every $`b`$ shots or sooner at each port on one side, unlimited storage on the other | $`\Theta_b(d\,\theta^{-2}\log(m/\delta))`$ |
| Port-local processing with temporal quantum memory and two-way classical communication | $`\Theta(d\log(m/\delta))`$ at fixed positive $`\theta`$ |

**One long-lived quantum buffer cannot compensate for periodic resets on the other side.** Take four ports, visibility $`1/\sqrt d`$ and fixed confidence. A joint receiver needs order $`d`$ shots. Split the ports equally and allow unlimited classical feedback. If each port on one side clears its quantum memory after at most a fixed number of consecutive shots, the optimum rises to order $`d^2`$, even when the other side can store and process every register together. The weak-visibility order with unrestricted temporal memory at every port and two-way messages remains open.

The joint receiver buffers complete shots, tests each candidate link with a reversible threshold of SWAP signs, and reads only the threshold bit for that link. For fixed visibility this joint measurement saves a factor exponential in the number of qubits per port in shots and emitted specimens. Wall-clock costs depend on the available memory, gates and routing.

## Unknown but fixed port bases

With four ports and success probability 3/4, independent unknown basis rotations at the ports raise the joint shot cost to **Θ(d²/θ²)**. Each rotation persists across shots. Compare [the purity measurement and the converse](science/extension.md), then run the [three-copy check](verification/check_extension.py) with NumPy. The aligned table above assumes a common basis.

## Read the result

| Question | Where to start |
| --- | --- |
| Which states are supplied and what counts as learning the wiring? | [Snapshot model](science/model.md) |
| How can the receiver test links that share a port? | [Threshold receiver and resource accounting](science/receiver.md) |
| Why can local quantum memory fail to close the gap? | [Exact-recovery lower bounds](science/bounds.md) |
| What changes when a receiver sends classical data only one way? | [One-way recovery law and its proof](science/one-way.md) |
| When can collision bits simulate a complete measurement record? | [Forests, cycles and two-way feedback](science/feedback.md#exact-simulation-on-a-forest) |
| What can a source or receiver engineer infer from it? | [Interpretation](science/interpretation.md) |
| How does this relate to quantum clustering and network inference? | [Related work](references/RELATED_WORK.md) |

For a worked four-port example, start with the [tutorial](learning/TUTORIAL.md). The [learning guide](learning/README.md) connects John Watrous's *The Theory of Quantum Information* to the result through the [source bridge](learning/WATROUS_BRIDGE.md) and [30 milestones](learning/MILESTONES.md).

Run the deterministic finite checks from this directory:

```bash
python3 verification/check_pairing.py
python3 verification/check_one_way.py
python3 verification/check_feedback.py
```

[Verification notes](verification/README.md) describe the checks and their scope.

## Certifying uncalibrated Bell wiring

With fixed unknown port rotations and zero tolerance for wrong wirings, optimal acceptance is the probability of no repeated spin and multiplicity label. For two pairs and two shots it is 3/8.

[Derivation](science/fixed-frame-wiring.md) · [Bell-Wiring-Reliability](https://github.com/GoGoKo699/Bell-Wiring-Reliability)

## How long must hidden port frames persist?

For four ports with fresh unknown rotations every b shots, b≥2, recovery costs order max(d²/θ²,d⁴/((b−1)θ⁴)) shots and single-shot refresh makes recovery impossible.

[Derivation](science/changing-bases.md) · [Worked connection](learning/README.md) · [Finite check](verification/check_changing_bases.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
