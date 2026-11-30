# wimmelbilder

Classical semiprime factoring through exact algebra, probability, and
Lean-checked mathematics.

Write $N=pq$ and $n=\lceil\log_2N\rceil$. Complexity bounds concern
each fixed semiprime; expectation is over the algorithm's randomness.

## Complete factorization bound

The strongest complete bound recorded here is expected bit work

$$
\exp((C+o(1))(\log N)^{1/3}(\log\log N)^{2/3})
$$

$$
C=\frac{9344/30}{1-2^{-1/3}}
$$

$$
1509 \lt C \lt 1510
$$

This refines the leading constant of an external multilevel descent. The
[complete cost proof](notes/smaller-degree-complete-descent.md) includes
source acquisition, rejected attempts, recursive calls and reconstruction.
The bound is asymptotic.

## One point and a new field

The [smaller-input source](notes/planted-point-exponent-transfer.md) returns
a verified factor or an eligible point with a fully factored value in a
newly sampled field, in expected work

$$
\exp(n^{1/6+o(1)})
$$

This is a component acquisition bound, not a complete factorization bound.

## Current target

The open target is expected bit work

$$
n^{O(\log^{\ast} n)}
$$

or the stronger polynomial bound

$$
n^{O(1)}.
$$

Here the star denotes iterated logarithms. Both targets remain open.

Several acquired algebraic structures already have polynomial readout.
The remaining arithmetic task is to prove a useful relation rate with
every trial charged.

The [critical path](notes/crown-jewel-critical-path.md) identifies the
active construction, its exact remaining estimate and alternative routes.

## Read the mathematics

The [manuscript](manuscript/conditional-annihilators-and-feedback.md)
contains the mathematical development. Proof sources are in `formalization/`,
executable work and saved results in `code/`, and working derivations in `notes/`.

## Reproduce

The Lean toolchain and dependencies are pinned. From the repository root,
with Lean managed by elan:

```sh
lake exe cache get
lake build Wimmelbilder
```

The [formalization guide](formalization/README.md) states the exact checked
scope and cached-build procedure. Lean checks finite algebraic,
probability and cost-ledger statements; the full arithmetic and expected
bit-cost arguments also use ordinary mathematical proofs.

The [code guide](code/README.md) gives experiment commands and dependencies.
Saved numerical runs are documented separately from kernel-checked proofs.

## History

The [research history](notes/research-history.md) preserves the former
front-page narrative, earlier constructions, detailed references and
complexity comparisons.
