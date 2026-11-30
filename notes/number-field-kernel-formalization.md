# Formal scope of the complete number-field square kernel

This records the earlier norm/tower reader. The
[new exhaustive reader](polynomial-kernel-formalization.md) has
deterministic polynomial dependence on the expanded field degree,
with its finite Lean scope and external analytic input documented
separately. The thirteen statements below remain unchanged.

The [ordinary algorithm](number-field-square-kernel.md) acquires the
entire binary square-product kernel of supplied nonzero number-field
elements and an exact root for each returned basis product. For degree
$`D`$, defining and atom bit lengths $`A,B`$, $`k`$ atoms, and
$`s=v_2(D)`$, its complete expected bit cost is

$$
\mathrm{poly}(D!,A,B,k+1)[C(k+s+2)]^{O(s)}.
$$

For odd degree, the direct reader has the stronger bound

$$
(D!)^{O(1)}\mathrm{poly}(A,B,k+1).
$$

The procedure is Las Vegas: every returned identity and separating row
is exactly verified, and the finite expected running time includes
negative answers and all prime-generation trials. These are ordinary
arithmetic and analytic complexity theorems, with the algebraic and
finite-dimensional ingredients below checked in Lean.

## Actual norm and odd-degree pullback: six statements

[OddNormSquareDescent.lean](../formalization/Wimmelbilder/OddNormSquareDescent.lean)
uses Mathlib's actual `Algebra.norm`, the determinant of multiplication,
with no assumed norm or squareclass oracle.

- `odd_power_square_root_pullback` gives the literal square root
  $`u/\gamma^r`$ from $`u^2=\gamma^{2r+1}`$ and $`\gamma\ne0`$.
- `scalar_square_root_norm_square` applies the actual norm to a square
  root of a scalar.
- `odd_degree_norm_square_root` proves that
  $`N(\beta)/\gamma^r`$ is a downstairs root when the degree is $`2r+1`$.
- `odd_degree_square_root_exists_iff` and
  `odd_degree_isSquare_algebraMap_iff` prove that an odd-degree extension
  creates no new scalar square classes, including zero.
- `square_norm_quadratic_over_odd_scalar_square_iff` proves the stronger
  fact used by the direct odd-degree reader: adjoining the square root
  of a square-norm element to an odd-degree extension creates no new
  square roots of original-base scalars. Its quadratic presentation is
  actual basis data, with characteristic different from two.

The positive odd `finrank` equality already excludes infinite-dimensional
extensions; a separate `FiniteDimensional` hypothesis is unnecessary.
Neither separability nor normality is assumed for norm pullback.
The formal norm is a mathematical determinant; the ordinary algorithm
supplies its explicit relative multiplication matrix and bit cost.

## Actual character cuts and finite termination: seven statements

[AdaptiveCharacterKernel.lean](../formalization/Wimmelbilder/AdaptiveCharacterKernel.lean)
defines each cut as an actual subspace intersection with a linear
character's kernel. It proves preservation of a true subspace when the
character vanishes there, strictness from an actual separating witness,
and the resulting dimension drop. The recursively defined finite
sequence preserves truth and telescopes those dimension charges.

A tested generating set contained in the true subspace certifies equality
with the candidate space. In an original $`k`$-dimensional label space,
there are at most $`k`$ separating cuts, regardless of adaptive row
selection. No independence of sampled rows is assumed.

These statements hold over an arbitrary field. Their application to
binary square parities, residue characters, exact finite-field
computations, and the existence and paid probability of a separating
prime are ordinary arguments. The Lean module asserts no prime-supply
or complexity theorem.

## Ordinary algorithm and application boundaries

The ordinary proof acquires every field and subfield description. It
constructs the normal closure of degree at most $`D!`$, explicitly nested
Sylow subgroups and their index-two chain, integral fixed-field
presentations, relative norm matrices and exact root pullback. One global
trace-Gram argument converts intrinsic heights to rational coordinate
lengths; it includes temporary adjunction bases and every intermediate
root, rather than relying on small final certificates.

The direct odd-degree reader uses a rational norm prepass and Stark's
quadratic-subfield theorem. The general reader uses its acquired normal
field to control base-field zeros and the signed Lagarias--Odlyzko
prime-ideal theorem. Its raw separating-prime probability includes the
primality-trial factor. Adaptive cuts stay in the original label space,
so no $`2^k`$ subset search or union bound over candidate parities occurs.

The existing quadratic norm and two-pass modules supply the tower algebra;
the complete recursive algorithm, field constructions, analytic estimates,
and expected bit-cost bounds remain ordinary proofs. With polynomial
external input bounds and $`D=2^{O(\log^{\ast}n)}`$, this acquired-input
operation takes $`n^{O(\log^{\ast}n)}`$ expected work.

This theorem requires supplied atoms. It does not acquire them, establish
a retained private-root law or legal specialization, or prove that any
nonzero returned parity is useful for factoring. No complete factoring
exponent improves here.

## Verification

Both frozen targets passed with Lean 4.35.0 and the repository's nine
dependency pins. Their thirteen public axiom reports contain only
subsets of `propext`, `Classical.choice` and `Quot.sound`. No numerical
observation is executed. The final integration reuses these completed
target artifacts; it is not a fresh compilation of every module.

Frozen source SHA-256 values are

```text
a533ba87ecbd4246375f5f719658dccfe2bdde2e3f9d357a4a5eeafd3f64c201  OddNormSquareDescent.lean
9dd03b5309be748774c5a2c1bc6ecc971b1b5d2eba25a9e156314682a61b940b  AdaptiveCharacterKernel.lean
b9c99df05af88b671c35574e8050cff0d4e47443bfcf84e2e722e4d1a831f9d8  number-field-square-kernel.md
```

The completed norm target log is
`/private/tmp/wimmelbilder-odd-norm-pinned-check.log`, SHA-256
`a0990c85c5a27a6df7c22c23fb9db096bb707a9532f44d776d8b8aeff0386d5d`.
The completed character target log is
`/private/tmp/wimmelbilder-adaptive-character-kernel-final-check.log`,
SHA-256
`1d0dc401023c80e2823102387ee6682d6670b2b957712e02e5f763105b3d4575`.

The completed ordinary-proof audit is
`/private/tmp/wimmelbilder-number-field-square-kernel-check.log`, SHA-256
`31ca838bb7b72328e8bec904b08347e1e3d5539e1dab3f99cf78c3edd8f2f96a`.
It records the independent mathematical and final analytic peer reviews.

The integration rechecks all thirteen axiom reports and nine pins in
`/private/tmp/wimmelbilder-number-field-axioms-check.log`, SHA-256
`a05cfd5284196bddf962e554e31fe0ac41e85035cdfb588062464a783dade7da`.
The 349-module umbrella passes in
`/private/tmp/wimmelbilder-number-field-umbrella-check.log`, SHA-256
`1a65e6566da7426dc96d62c80c7660a3490ff33c40e6c53114d0fc37b7f10725`.
Both integration checks are warning-free; the distinction between
checked algebra and the ordinary complete algorithm remains in force.

For a separate complete cached-library recheck, the pinned checker
accepts the completed norm dependency build as an additional overlay.
That broader check, distinct from this stage's target-and-umbrella
receipts, can be run locally with

```sh
python3 formalization/check_cached.py \
  --lean /Users/sasha/rumor/round13_sources/lean-4.35.0-darwin_aarch64/bin/lean \
  --packages /Users/sasha/rumor/round13_sources/IsaacRudich-SubexponentialDeterministicFactoring-c91cc3f/.lake/packages \
  --dependency-overlay .lake/odd-norm-overlay \
  --dependency-overlay .lake/quadratic-deficit-overlay \
  --dependency-overlay .lake/derivative-overlay
```

These cache locations are local configuration, not new dependency pins.
