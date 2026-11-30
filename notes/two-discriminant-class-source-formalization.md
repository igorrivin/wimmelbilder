# Lean scope for the factored class source

[FactoredClassSource.lean](../formalization/Wimmelbilder/FactoredClassSource.lean)
checks six public statements used by the
[two-discriminant source](two-discriminant-class-source.md).
All declarations belong to namespace `SemiprimeDiscussion`.

| Theorem | Checked conclusion |
| --- | --- |
| `factored_class_shell_sum` | The literal finite shell sum equals $`L2^{L+1}+1`$. |
| `factored_class_shell_normalizer_bounds` | The actual sum is positive and is at most $`2A(L+1)`$ when $`2^L\le A`$. |
| `factored_class_shell_weight_bounds` | Every selected shell has a positive rational weight at most one. |
| `factored_class_pair_acceptance_bound` | The actual integer proposal bounds make the thinning numerator smaller than its denominator and give a valid rational coin. |
| `factored_class_proposal_mass` | The written shell, interval and thinning probabilities multiply to exactly $`1/(2Z)`$, with nonzero denominators derived from positivity. |
| `factored_class_balanced_coefficients` | The discriminant equation, reduction inequalities and integer public guard bound all three coefficients. The desired coefficient bound is a conclusion, not a premise. |

The last theorem uses an integer upper square-root bound $`s`$ with
$`\Delta\le s^2`$ and the actual guard $`s\le a n^6`$.
It proves $`0<c`$, $`a\le s`$, $`|b|\le s`$ and
$`c\le s n^6`$. Relating $`s`$ to an integer square-root
computation and obtaining the written bit cap are ordinary arguments.

The existing
[ClassSquareCancellation.lean](../formalization/Wimmelbilder/ClassSquareCancellation.lean)
already proves the actual finite-group square-fiber equivalence,
square-fiber cardinality and preimage cardinality for any finite set of
actual squares. No new assumption about fiber capacity replaces those
proofs. The identification with quadratic ideal classes and the
conditional sampling law are ordinary mathematics in the source note.

The new module does not formalize Kalai's distribution, local ideal-root
assignment, canonical quadratic-form reduction, Tatuzawa's theorem,
the cusp count, factor recovery or expected running time. Those steps
have ordinary proofs and primary references. In particular, these six
finite statements are not a formal proof of class halving or a faster
complete factorization algorithm.

With the repository's pinned toolchain and dependencies, the module
can be rebuilt with:

```sh
lake build Wimmelbilder.FactoredClassSource
```

The six statements passed the final isolated pinned Lean 4.35.0 target
check without warnings and passed independent literal mathematical
review. Every axiom report contains only `propext`, `Classical.choice`
and `Quot.sound`. All nine dependency revisions were checked; existing
artifacts were reused with no new dependency build.

| Artifact | SHA-256 |
| --- | --- |
| `FactoredClassSource.lean` | `6ba52566c5a00ee08c3b91c69ab2d44d57050487ee9c247639fd6cef71f9e0b9` |
| Pinned target log | `e8693aa7e59f6be183fd3a0ecb992485a28867ac0af0531b868e2509e1d727fc` |

The local log is
`/private/tmp/wimmelbilder-factored-class-source-pinned-check.log`.

The 376-module registry and umbrella imports agree. The final
umbrella-only check passed with all nine dependency revisions verified
and every previously checked module artifact present. It reused those
artifacts; it did not recompile 376 modules or build dependencies.
Its log is `/private/tmp/wimmelbilder-factored-class-source-376-umbrella.log`,
with SHA-256
`cc3ae5ffc66cbec8189956fd54fb43e554601bcfe88fdf73bebce7e4d55c8832`.
