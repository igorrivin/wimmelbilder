# Formal scope of the real-sign correction

The [selected source](shared-determinant-target-source.md#71-a-finite-correction-of-the-real-signs)
now includes a deterministic negative constant shift of its cubic quotient.
This is necessary: the earlier canonical lift gives a negative real image
of the tested element whenever its explicit size guard holds. The shifted
source instead gives a totally positive element. Neither assertion equates
total positivity with being a square.

[DeterminantRealSign.lean](../formalization/Wimmelbilder/DeterminantRealSign.lean)
defines the literal product, interpolation tail and cubic expression

$$
L(x)=\prod_i(x-a_i),\qquad
F(x)=L(x)Q(x)+\sum_i c_i\prod_{j\ne i}(x-a_j).
$$

Its six exported statements prove the following.

- `determinant_centering_congruences`: subtracting
  $\ell NKL$ preserves each actual target value and every integer
  evaluation modulo $N$.
- `determinant_floor_shift`: the actual choice
  $K=\lfloor(B+C)/M\rfloor+1$ makes $y-MK\lt-C$ whenever
  $M\gt0$ and $y\le B$.
- `determinant_cubic_bounds`: a monic cubic with nonnegative
  coefficients is bounded above by its value at $N$ on $[0,N]$
  and below by $x^3$ there.
- `determinant_signed_tail_bound`: the adjacent signed terms are
  nonpositive; coefficient and distance bounds on the remaining
  terms give an actual upper bound on their sum.
- `determinant_centered_root_positive`: applying that floor shift
  to the literal form excludes every root with $L(x)\lt0$;
  the positive prescribed values exclude $L(x)=0$.
- `determinant_real_hom_sign`: for an even number of factors,
  an ordered-field image of the aggregate has exactly the sign
  of $L$; a negative image excludes a square.

The root-positivity theorem takes the sorted-gap geometry as an explicit
hypothesis: a point with negative $L$ lies between two nodes with the
specified residue signs, and is at distance at least one from all other
nodes. It also takes the positive target products as hypotheses. It
derives the form's sign and the root's positive product; neither is
assumed. The private helper proves the partial-fraction identity from
the actual finite sum and product.

The ordinary source proof derives that geometry from distinct sorted
integer nodes and alternating determinant signs. It also proves
coefficientwise congruences, preservation of the derivative and
monicity, the bit-length bound, and the changed source law. The
intermediate value argument establishing a negative real embedding for
the discarded canonical lift is ordinary. The finite Lean module does
not formalize those steps or assert a global-square frequency.

The final target passed with Lean 4.35.0 and the pinned cached
dependencies. Its six axiom reports contain only `propext`,
`Classical.choice` and `Quot.sound`. There are no placeholders,
custom axioms or native-decision proofs. A first compilation needed
the already available nonzero hypothesis supplied to `field_simp`;
an unused section instance was then removed. The six theorem
statements were unchanged, and the final check has no warnings.

Final source SHA-256:
`484c20898150a33175ac21e5d78b7d1b5bfd97d4e50ca49d74d3d277f872d172`.
The saved target log is
`/private/tmp/wimmelbilder-determinant-real-sign-clean-check.log`,
SHA-256
`f25ff2c8b0fe7a140e83b74942aa2626419277457b6b9b06d2abdd6e35f376fd`.

After registration, the 340-module umbrella and all dependency-pin
checks passed, reusing the completed target artifacts. The wrapper
asserted the registry count before checking the umbrella; its saved
log is `/private/tmp/wimmelbilder-determinant-real-sign-umbrella-check.log`.
No numerical experiment or fresh dependency build was run.
