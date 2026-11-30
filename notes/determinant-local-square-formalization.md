# Formal scope of the negative prescription and local square conditions

The [revised source](shared-determinant-unramified-source.md) prescribes
$`J=-1+LT+MV`$, chooses prime nodes in one class modulo eight, and
makes every calibration integer even. These are acquired operations
with polynomial expected work. Their ordinary local analysis proves
that $`K(\sqrt\gamma)/K`$, when nontrivial, is unramified everywhere
and split at the real places and at primes above two.

[DeterminantLocalSquare.lean](../formalization/Wimmelbilder/DeterminantLocalSquare.lean)
checks five finite statements used in that argument.

- `determinant_negative_polynomial_correction` applies the actual
  least-residue coefficient correction from the preceding module.
  From the computed division identities it derives
  $`F=S^2+L(-1+LT+MV)`$, including the final constant shift, and
  preserves every actual interpolation target.
- `determinant_negative_order_bezout` constructs the geometric sum
  $`E=1+MV+(MV)^2+(MV)^3`$, derives $`\gamma A-JE=1`$, and
  gives the explicit reverse generator $`\gamma=\gamma^2A+S^2E`$.
- `determinant_negative_square_ideal` proves
  $`(\mathrm{span}\{\gamma,S\})^2=\mathrm{span}\{\gamma\}`$ in
  any commutative ring from the displayed scalar certificates.
- `determinant_eight_factor_product` derives

$$
\prod_{i=1}^{2h}(a_i-\alpha)
  =\bigl((a_0-\alpha)^h\bigr)^2(1+8t)
$$

  from the actual inverse of $`a_0-\alpha`$ and integer-multiple
  certificates for $`a_i-a_0=8z_i`$. Membership in $`1+8R`$ is
  derived by finite multiplication.
- `determinant_dyadic_depth` proves the finite integer-valuation
  contradiction: closeness of unequal factor depths, the square
  equation, and the interpolation bound in the equal-depth case
  force every depth to be at least $`3e`$ and the total to exceed
  $`2e`$.

The last statement uses a conditional interpolation hypothesis:
when all factor depths coincide, the valuation of the interpolation
sum is at least $`e`$ plus the sum of the other factor depths.
It does not require the valuation of a sum to exceed the valuation
of every summand in general. This is exactly the branch in which
the ordinary proof uses that estimate.

The ordinary source acquires the polynomial-division and Bezout
certificates and proves the modulo-eight prime-source law, the even
CRT lifts, coefficient heights, and complete costs. The local proof
derives the finite valuation hypotheses from a discrete valuation,
applies Hensel's lemma, and treats the odd primes and real embeddings.
Hilbert class field theory then identifies the remaining obstruction
as a quadratic character of the ordinary ideal class group.
Those local-field, class-field and source-rate statements are not
Lean theorems in this module.

In particular, the acquired ideal's class is not asserted to be
that character, and its principality is not equated with $`\gamma`$
being an element square. An odd class number is a sufficient
ordinary criterion; no frequency estimate for it under the source
is assumed.

All five final statements passed with Lean 4.35.0 and the pinned
cached dependencies, without warnings. The Bezout identity reports
`propext` and `Quot.sound`; the other four additionally use
`Classical.choice`. There are no placeholders, custom axioms or
native-decision proofs.

The first compiled version had an interpolation premise stronger
than the source supplies. Review replaced it by the conditional
equal-depth premise, strengthening the theorem and matching the
actual application. The changed target was rechecked; the first
four statements were unchanged.

Final source SHA-256:
`01f5194db5c70dd880f89815f026d3cf6632c715ff6bf64a31a6297cac23e40b`.
The final saved log is
`/private/tmp/wimmelbilder-determinant-local-square-final-check.log`,
SHA-256
`2188a9adec8bcf54da4da997c537206d741c2096a5121cdfc416fc38cdba78a9`.

The 343-module umbrella and all dependency-pin checks also passed.
The wrapper asserted the registry count and reused the completed
target artifacts. No fresh dependency build or numerical experiment
was run. The saved umbrella log is
`/private/tmp/wimmelbilder-determinant-local-square-umbrella-check.log`.
