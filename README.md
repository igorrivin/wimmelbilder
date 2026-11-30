# wimmelbilder

Classical semiprime factoring through exact algebra, probability, and
Lean-checked mathematics.

Write $N=pq$ and $n=\lceil\log_2N\rceil$. Complexity bounds concern
each fixed semiprime; expectation is over the algorithm's randomness.

## Complete bound

The strongest complete bound recorded here is expected bit work

$$
L_N[1/3,C]
=\exp\!\left((C+o(1))(\log N)^{1/3}(\log\log N)^{2/3}\right),
\qquad 1509<C<1510.
$$

Here $C=(9344/30)/(1-2^{-1/3})$. This refines the leading constant
of an external multilevel-descent construction. The
[complete cost proof](notes/smaller-degree-complete-descent.md) includes
source acquisition, rejected attempts, recursive calls and reconstruction.
The bound is asymptotic.

## Current target

The working target is $n^{O(\log^*n)}$ expected bit work, or better.
Here $\log^*$ counts iterated logarithms. This target remains open.

Several acquired algebraic structures already have polynomial readout.
The remaining arithmetic task is to prove a useful relation rate with
every trial charged.

The [critical path](notes/crown-jewel-critical-path.md) identifies the
active construction, its exact remaining estimate and alternative routes.

## Read the mathematics

The [manuscript](manuscript/conditional-annihilators-and-feedback.md)
contains the mathematical development. The repository is organized as:

| Directory | Contents |
|---|---|
| `manuscript/` | Exposition and proofs |
| `formalization/` | Lean statements with explicit hypotheses |
| `code/` | Algorithms, independent checks and saved computations |
| `notes/` | Derivations, research decisions and detailed history |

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
