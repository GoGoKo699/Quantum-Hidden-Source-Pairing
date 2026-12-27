# What the shot gap measures

The source stores one persistent fact, its matching of physical ports. The random states are disposable. Every active link supplies a correlation in the exchange observable, while every port is individually maximally mixed on the full run. Measuring two ports jointly detects this correlation at dimension-independent strength. A common-basis receiver sees it as a small change in the rate of an already rare equality event.

The separation holds on the same emitted specimens. The receiver learns a classical wiring diagram from a mixture of product states across ports. The resource it uses is a joint quantum measurement across ports. Preparations within a port can be entangled across that register's qubits.

## Local storage and visibility

The full port-local lower bound allows temporal processing of every specimen received at a given port. The proof does not reduce that model to independent measurements. On the hard quartet family, classical communication still leaves ambiguous quartet assignments until enough correlation survives the partial-transpose bound. At fixed positive visibility this gives a sharp penalty proportional to the local dimension.

With one-way communication across a fixed balanced cut, the same dimension penalty persists at every visibility even if each side jointly processes all of its port streams. The first side's record has the same law for every cross-cut matching. The other side sees the first POVM effect through a product depolarizing channel. Its divergence from the maximally mixed reference is at most the divergence attained by common-basis collisions, in either direction. This bounds the information available for recovering the matching and the evidence required to make an error rare. [One-way proof](one-way.md)

With two-way messages, the [bounded-block theorem](feedback.md) retains the sharp dimension penalty at every visibility if the coherent blocks on one side have bounded length. A reset must cut all quantum connections to the next block. Reusing even a single qubit coherently for the whole stream need not meet this condition.

There is a distinction between simulating a record and matching a shot count. On a fixed true link, grouping successive shots in pairs at one end and offsetting the grouping by one shot at the other gives a path. Every such measurement record can be simulated from independent collision bits at that wiring. Aligning the two groupings gives parallel edges, and a pair of local Bell projections can defeat the simulation. Both arrangements allow the same optimal shot order when used across ports.

Independent common-basis collisions attain the upper bound for unrestricted two-way port-local processing. The optimum dependence on weak visibility in that model remains open. Measurements that are positive under partial transpose across a cut include all local protocols across that cut and can be more permissive than actual local protocols.

## Receiver choices

A buffer holding all shots supports the minimum shot scaling. A round-robin schedule compares disjoint candidate edges in each shot and uses only a single coherent snapshot at a time. The [receiver chapter](receiver.md) charges both schedules for all emitted registers, even when their outcomes are unused. The upper bound uses ideal pair exchanges. In a concrete layout, moving registers, storing them through the sequence, and preserving a sufficient exchange contrast can change the engineering comparison.

The source promise is essential. The same latent state is shared within a shot, and fresh latent variables are independent across shots. If the preparation label is recorded and supplied, classical matching can use that side information. If the latent state is repeated across shots, separate ports can build estimates of it. Here the stable object is the wiring itself.

The joint threshold test uses only the two-port exchange contrast and independence across shots. With an independently justified margin for candidate links and nonlinks, the same test can recover a more general graph of exchange correlations. The matching model supplies a realizable family and sharp lower bounds on its own. Arbitrary graph promises can have additional compatibility and precision constraints.
