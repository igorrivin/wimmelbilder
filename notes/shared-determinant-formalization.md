# Formal scope of the shared determinant source

The [source](shared-determinant-target-source.md) constructs one field
with many determinant-product targets. The
[local and square-test analysis](shared-determinant-target-parity.md)
and the [finite-field sampling proof](irreducible-square-values.md)
explain the arithmetic and complete work. Three Lean modules check
24 finite statements used in those proofs.
The subsequent [real-sign correction](determinant-real-sign-formalization.md)
adds six checked statements and is part of the selected prime-seed trial.
The unshifted canonical lift has a proved negative real image under
its size guard; its square-event probability is then zero.

## Actual interpolation and seed incidence

[SharedDeterminantSource.lean](../formalization/Wimmelbilder/SharedDeterminantSource.lean)
defines the point linear forms, their product, the Bezout interpolation
basis and its sum. Its six exported theorems prove:

- `determinant_kernel_at_point`: the explicit product vanishes at
  every original point.
- `determinant_basis_at_point`: the actual basis evaluates to its
  determinant product on the diagonal and to zero elsewhere.
- `determinant_interpolant_values`: summing that basis acquires all
  prescribed determinant-multiple values. Compatibility is derived,
  rather than assumed.
- `determinant_correction_preserves_values`: multiplication by the
  displayed common kernel preserves all those values.
- `determinant_modular_root_correction`: the explicit correction
  gives a zero at the additional point from an inverse certificate,
  while retaining the original values.
- `determinant_prime_batch_root_pullback`: for one denominator and
  an odd number of numerator coordinates, a root of their full product
  pulls back to the product of all original seed ratios after the exact
  denominator-power correction.

These are identities of the literal polynomial expressions, represented
as functions on two ring coordinates, and of a commutative group.
The code does not formalize the polynomial degree, coefficient height,
finite-field calibration, legal trace-dual specialization or retained
private-root probability. The inverse and Bezout certificates in the
statements are acquired by the ordinary algorithms.

## Exact determinant products

[SharedDeterminantProduct.lean](../formalization/Wimmelbilder/SharedDeterminantProduct.lean)
first proves the symmetric off-diagonal product identity in a
commutative monoid. It then instantiates it with integer absolute
determinants and natural absolute determinants, including the source's
literal erased-index product $D_i$.

Its twelve exports include the symmetry statements, the corrected
target identity, and the square-cofactor specialization

$$
\prod_i\left(\left|\prod_{j\ne i}\Delta_{ij}\right|s_i^2\right)
=\left(\prod_{i<j}|\Delta_{ij}|\prod_i s_i\right)^2.
$$

The finite identities allow empty index sets and zero determinants.
The arithmetic source separately enforces its nonzero determinants.
No number-field norm or global square is asserted by these identities.

## The finite character-pattern count

[SquarePatternCount.lean](../formalization/Wimmelbilder/SquarePatternCount.lean)
defines the literal rational product mask and the selected finite set.
Its six exports check the mask bounds, its indicator property away
from zero arguments, its actual powerset expansion, the resulting
mass lower bound, removal of an exceptional set, and the final count

$$
\frac{|A|}{2^m}-mH-|B|
\le
\#\{x\in A\setminus B:\chi_i(x)=\varepsilon_i\text{ for all }i\}.
$$

The nonempty character-sum bounds and inclusion of every zero argument
in $B$ are explicit hypotheses. The selected-set cardinality is a
conclusion. The module does not assert Weil's theorem, the proper
subfield bound, or the correspondence with irreducible polynomials.
Those are ordinary arguments in the sampling note. The weaker finite
constant is sufficient for its numerical margin; a rational
$H=\lceil\sqrt{q^d}\rceil$ suffices.

The powerset is used in a proof identity. The source algorithm samples
the prescribed value classes by interpolation and does not execute
that exponential expansion.

## Validation

All three final targets passed with Lean 4.35.0 and the repository's
pinned cached dependencies. Reported axioms are only `propext`,
`Classical.choice` and `Quot.sound`; some elementary symmetry
statements use fewer. There are no placeholders, custom axioms or
native-decision proofs.

The first five-theorem interpolation check passed with one deprecated
lemma warning, which was removed. Adding the prime-batch pullback
required correcting a group-lemma name; its final six-theorem check
passed without warnings. No theorem statement was weakened.

| Module | Final source SHA-256 |
|---|---|
| SharedDeterminantSource | `9a1844ae06cf5ab8db223806e2c759c351d9a760ee55db01c961c5ea812ffddb` |
| SharedDeterminantProduct | `dd948df8d1dbb10c05058ff02abce96289c3d56c061368519fcf13f7320c3b33` |
| SquarePatternCount | `175dcf51912665fc95278f84dbddb745be58c3522615b3a3f7d46c342df41b32` |

The final source log is
`/private/tmp/wimmelbilder-shared-determinant-source-six-final-check.log`,
SHA-256
`b924821fee3076f05cb187bc6799d47ad475049b5422e0cb9bcfafa1066c16c2`.
The final product log is
`/private/tmp/wimmelbilder-shared-determinant-product-check.log`,
SHA-256
`2423e21e935b78a78f8563686e9ca0aad245989c768f4a81afe5d06e47831f22`.
The final character-pattern log is
`/private/tmp/square-pattern-count-pinned-pass.log`, SHA-256
`3b88a65b716193c66e9684e60c1fff2d023b995bb0e249561c33579b0621f5ab`.
After registration, the 339-module umbrella and dependency-pin checks
passed. This check reused the completed target builds and performed
no new dependency build or numerical experiment.

The ordinary construction acquires the common field and the selected
nonzero seed parity in polynomial expected work. These finite proofs
do not establish a lower bound on the probability that the tested
aggregate is a global square, or a complete factoring bound.
