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
space is the true space. The new algorithm uses that rule at doubling
prime cutoffs.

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

The source review followed the solution's local import closure,
including the vendored class-field development. It found no executable
custom axiom, admitted proof or unsafe proof mechanism in that closure.
The pinned external
[Lean verification run](https://github.com/AxiomMath/DedekindZetaZeroFree/actions/runs/38381604779)
completed its build successfully. Its comparator job was skipped.
We did not rebuild this external project or obtain a fresh compiled
`#print axioms` report for it. Its own metadata reports the three
standard Lean axioms; this is distinguished from our local checks.
The external project is not imported into this repository.

The ordinary argument derives a degree-uniform smoothed prime-ideal
estimate from that theorem and the explicit formula. It then supplies
a common polynomial numerical prime cutoff for every binary product
of the original atoms. Enumeration, reduction of the atoms, linear
algebra, global square testing and coordinate-height bounds are all
charged. These analytic and bit-complexity arguments are not
formalized by the two finite Lean theorems.

## Relation to factoring

The algorithm permits polynomially growing field degree and arbitrary
supplied nonzero elements. It does not acquire the elements, bound
their squareclass rank, provide a private-root law, or prove a useful
relation probability. No new complete factoring exponent follows
from this reader alone.

## Local verification

The frozen target passed with Lean 4.35.0 and all nine repository
dependency pins. Its two axiom reports contain only `propext`,
`Classical.choice` and `Quot.sound`. There were no warnings or
dependency builds. The 386-module umbrella then passed using the
already checked target artifacts; this was not a rebuild of every
old proof.

Frozen source SHA-256 values are:

```text
81acf200e80312271be6c225f0210c3b430370d2f98f2e988e6be3982200f319  ExhaustiveCharacterKernel.lean
7976a83749ce9b7611d32eca191e49b82bc9996db936a179cf28b1ad1846d1ba  polynomial-number-field-square-kernel.md
```

The target log is
`/private/tmp/wimmelbilder-exhaustive-character-kernel-final-check.log`,
SHA-256
`d1577b9fce28ab40efa14fcf7a1e1e1fc592aedd34d2f5c712dd4e99199611b6`.
The umbrella log is
`/private/tmp/wimmelbilder-polynomial-kernel-386-umbrella.log`,
SHA-256
`48b7c85d3a34276f57c43f184a40dd41b97f47f8793f768d524243ec12bbe60e`.

The independent external-source audit receipt is
`/private/tmp/dedekind-zeta-09afbb4-independent-audit.md`,
SHA-256
`12e0af41a1571f105f0d5713adcdb5ca76191d070a4014c52d426006e079d04c`.
It records the precise external verification limits described above.
The ordinary proof and the local finite statements also received
independent literal mathematical reviews.
