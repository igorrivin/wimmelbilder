# Formal scope of the polynomial supplied-field kernel

The [ordinary proof](polynomial-number-field-square-kernel.md) computes
the entire square-product kernel of a supplied list in an explicitly
given number field, with exact basis roots, in deterministic polynomial
bit time. The field degree is part of the input.

## Finite exhaustive enumeration

[ExhaustiveCharacterKernel.lean](../formalization/Wimmelbilder/ExhaustiveCharacterKernel.lean)
imports the existing adaptive-character construction. Its two public
theorems identify the actual recursively intersected spaces with the
kernel of the finite coordinate map, and characterize exact recovery
of a true subspace by separation of every vector outside it. Their names
are:

- `exhaustive_character_spaces_kernel`;
- `exhaustive_character_complete_iff`.

The true subspace, linear characters, their vanishing on that subspace
and the finite separating condition are explicit data or hypotheses.
The proof does not assume that a chosen arithmetic source has a
nonzero useful parity. In the application, the rows are the actual
quadratic characters at enumerated degree-one residue maps.

The earlier
[AdaptiveCharacterKernel.lean](../formalization/Wimmelbilder/AdaptiveCharacterKernel.lean)
also verifies the exact stopping rule: if the tested basis consists of
true members and true members have never been removed, the candidate
space is the true space. This remains an optional implementation.
The current algorithm has the explicit cutoff $`X=(64\Lambda)^{64}`$
and can test its final basis once.

## Finite analytic inequalities

[SmoothedZetaWeight.lean](../formalization/Wimmelbilder/SmoothedZetaWeight.lean)
adds three derived statements:

- `smoothed_zeta_weight_le_resolvent`: for an actual complex number
  in the closed critical strip, the Mellin weight is bounded by the
  real part of the resolvent at two;
- `smoothed_zeta_finite_weight_sum`: the corresponding finite sum,
  allowing repeated zeros through repeated indices;
- `smoothed_zeta_explicit_cutoff`: for every real $`\Lambda\ge1`$,
  the three displayed error bounds at $`X=(64\Lambda)^{64}`$ sum
  to less than $`X/12`$.

These prove the inequalities rather than assuming them. They do not
formalize the Hadamard identity, infinite zero sum, contour shift,
gamma estimates or prime-ideal theorem. The
[analytic appendix](smoothed-prime-ideal-estimate.md) proves those
implications in ordinary mathematics under its explicit zero-free
hypothesis, with constant $`20`$ and no hidden degree dependence.

## Analytic input and its verification scope

The external input is
[Cureton–Thorner, Theorem 1.1](https://hexagonmath.org/pdf/2610.00200v2).
Its formal statement is
[DedekindZetaZeroFree.main](https://github.com/AxiomMath/DedekindZetaZeroFree/blob/09afbb4ce6570c1615d58509dc197fc9f0956b7d/Solution/DedekindZetaSolution.lean)
at revision
`09afbb4ce6570c1615d58509dc197fc9f0956b7d`.
It quantifies over every number field, agrees with Mathlib's Dedekind
zeta series in its convergence half-plane, and gives nonvanishing on
$`\Re s>31/32`$ away from the pole. There is no cyclotomic,
normality or unproved analytic premise in that statement.

The independent semantic review follows the declaration to Mathlib's
actual ideal-counting Dirichlet series and checks uniqueness of its
continuation on the punctured plane. The source-level trust review
includes all 3,842 project and 1,658 vendored modules in the used
closure. Proved opaque declarations, ordinary congruence/equation
generation and local reducibility settings were inspected individually;
they are not treated as proof admissions.

The [external verification record](dedekind-zeta-verification.md)
records the exact source, compiler and dependencies, the fresh build,
and the separate compiled axiom reports. These checks replace reliance
on an upstream CI badge or source search alone. The external project
is checked separately, not imported into this repository.

The ordinary argument derives the smoothed estimate with explicit
constant 20 and the common cutoff $`X=(64\Lambda)^{64}`$ for every
binary product. Enumeration, reduction of the atoms, linear algebra
and global square testing are charged. The root coordinates are bounded
directly by an integer trace vector and the adjugate of the original
trace Gram matrix. These analytic and bit-complexity arguments are
not asserted by the five finite local Lean claims.

## Relation to factoring

The algorithm permits polynomially growing field degree and arbitrary
supplied nonzero elements. It does not acquire the elements, bound
their squareclass rank, provide a private-root law, or prove a useful
relation probability. No new complete factoring exponent follows
from this reader alone.

## Local verification

The original two `ExhaustiveCharacterKernel` statements passed with
Lean 4.35.0 and all nine repository dependency pins. The three new
`SmoothedZetaWeight` statements passed under the same compiler and pins.
Every axiom report contains only `propext`, `Classical.choice` and
`Quot.sound`; there were no target warnings.

The new target needed eight official pinned Mathlib dependency modules.
They were compiled into the isolated `.lake/smoothed-zeta-overlay`,
without patching their sources or overwriting old artifacts. This
overlay must precede `.lake/endpoint-irred-overlay` in `LEAN_PATH`.
The 395-module umbrella passed from a snapshot containing exactly the
registered sources, reusing checked target artifacts. This was not a
rebuild of the earlier proofs and did not import the external project.

Frozen source SHA-256 values are:

```text
81acf200e80312271be6c225f0210c3b430370d2f98f2e988e6be3982200f319  ExhaustiveCharacterKernel.lean
3c895fd6b4dc29f03d984a02de7d4e1be6915226efc6ba82b5e05fbf92a7c2b9  SmoothedZetaWeight.lean
bf033492d1e3988960b21322f69008d767eb49a9013c3c583a412a77998e85b5  polynomial-number-field-square-kernel.md
395dced2481c2b7f1a125afced64e6a309a1bb735f43c655ca2c92c784244938  smoothed-prime-ideal-estimate.md
```

The original exhaustive-kernel target log is
`/private/tmp/wimmelbilder-exhaustive-character-kernel-final-check.log`,
SHA-256
`d1577b9fce28ab40efa14fcf7a1e1e1fc592aedd34d2f5c712dd4e99199611b6`.
The new target log is
`/private/tmp/wimmelbilder-smoothed-zeta-weight-final-check.log`,
SHA-256
`6ac37e0323b9466844b04697284e0670fb5cd9d062b849497b4ed954d37c51b0`.
The eight-module dependency log is
`/private/tmp/wimmelbilder-smoothed-zeta-dependencies.log`, SHA-256
`71ef1cf2da9730170ce7eafd25af44387f03d131e0c2ae941c32b09ff58a43e6`.
The current umbrella log is
`/private/tmp/wimmelbilder-smoothed-zeta-395-umbrella.log`, SHA-256
`c0d37f5d484afca474adfba3d80b9f6c64a0f71fba0c53934b494f10c8cbbfa0`.

The actual finite statements, complete analytic appendix and downstream
arithmetic and bit-cost proof received independent literal mathematical
reviews. The external build has its own compiler, pins and receipts in
the linked verification record; local umbrella success does not certify
that external project.
