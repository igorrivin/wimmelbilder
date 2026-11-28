# wimmelbilder

Exact algebraic methods for semiprime factorization, developed through mathematical proofs, Lean formalization and reproducible computation.

The aim is a public algorithm that recovers the factors of $N=pq$ in polynomial expected bit work, measured in $n=\lceil\log_2 N\rceil$.

## The construction

The counting route uses quadratic gate systems and a sparse cubic carry-state system. Each local source constraint has a constant-size affine-piece representation; the quadratic route also supports phase representations. Products, elimination, global affine substitution and certified affine XOR compression preserve the required counts or parities. One- and two-bit parity moments recover a factor; the protected-boundary compiler acquires one message and shares it across the moment readout.

We have proved polynomial bounds for individual algebraic operations and for coefficient precision. For the phase compiler, coefficient numerators need at most $I+V+1$ magnitude bits and denominators divide $2^I$, for $I$ source constraints and $V$ variables. The repository also develops fixed-degree closure and flat-completion algorithms, structured order sources, and conditional expected-time reductions from verified relations.

**The current proof target is polynomial expected acquisition and contraction work on each arithmetic input.** Shared comparator tensors and specified carry-prefix families have polynomial exact operations. The coupled inverse-interval count now has a complete chart algorithm; a separate involution identity reduces scaled-mask parity to checking at most four roots against the retained mask. General chart aggregation remains the target. Certified prefix queries can retry locally: their mean-cost/completion-probability ratios add along the reached path. Experiments record all declared outcomes, including incomplete runs.

The [manuscript](manuscript/conditional-annihilators-and-feedback.md) contains the mathematical development. The [adaptive roadmap](notes/adaptive-critical-path.md) identifies the next proof steps, and the [complexity table](notes/complexity-for-blake.md) separates established bounds from their remaining hypotheses.

## Repository

| Directory | Contents |
|---|---|
| `manuscript/` | Theoretical exposition and proofs |
| `formalization/` | Lean statements with explicit hypotheses |
| `code/` | Algorithms, independent checks and recorded computations |
| `notes/` | Working derivations, experiments and research decisions |

## Reproduce

The Lean toolchain and dependencies are pinned. With Lean installed:

```sh
lake exe cache get
lake build
```

See [formalization/README.md](formalization/README.md) for the exact checked scope and [code/README.md](code/README.md) for experiment commands and dependencies. Numerical results remain separate from kernel-checked proofs.
