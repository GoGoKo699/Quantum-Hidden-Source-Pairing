# Learn hidden source pairing

Start with the [worked tutorial](TUTORIAL.md) to follow one four-port experiment from the source to the recovered wiring. The [Watrous bridge](WATROUS_BRIDGE.md) points to the textbook sections and connects them to the project’s model and proofs. The [30-milestone map](MILESTONES.md) covers the complete story, from one port’s state to the limits of any receiver.

For the exact statements and assumptions, start with the [scientific model](../science/model.md). The [receiver](../science/receiver.md), [shot lower bounds](../science/bounds.md), [one-way proof](../science/one-way.md) and [feedback theorem](../science/feedback.md) give the constructions and proofs.

## Certifying uncalibrated Bell wiring

Read John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge, 2018, §§2.3 and 7.1–7.2. Separate the spin action of the port rotations from the untouched multiplicity spaces. Derive the two-shot label probabilities. Then follow the [joint argument](../science/fixed-frame-wiring.md).

## How long must hidden port frames persist?

For one fixed pair of ports, count pairs of shots inside the same rotation window. Changing the window length from one to two introduces the first comparison that can survive the frame average.

[Follow the argument](../science/changing-bases.md) · [Check the example](../verification/check_changing_bases.py)
