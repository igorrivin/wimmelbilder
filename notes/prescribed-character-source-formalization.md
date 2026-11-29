# Lean scope for the prescribed-character rescaling

[PrescribedCharacterSource.lean](../formalization/Wimmelbilder/PrescribedCharacterSource.lean)
checks the finite pair-rescaling operation used by the
[prescribed-character source](prescribed-character-source.md).
It uses the actual polynomials

$$
 q_a(Y)=Y^2+aY-1,\qquad
 F_{a,b}(Y)=2+R(Y)q_a(Y)q_b(Y),
$$

where $R$ contains every factor unchanged by the rescaling. Put
$R_0=R(1)$ and $R_1=R'(1)$. The module defines the actual quadratic

$$
 D_{a,b}(Z)=2R_0aZ^2+ab(R_1+2R_0)Z+2R_0b.
$$

Five exported statements are checked:

1. `prescribed_pair_rescaling` derives both
   $(za)(z'b)=ab$ and $F_{za,z'b}(1)=F_{a,b}(1)$ from
   the literal inverse identity $zz'=1$.
2. `prescribed_pair_derivative_identity` differentiates the actual
   completion polynomial and proves
   $zF'_{za,z'b}(1)=D_{a,b}(z)$. The quadratic is derived from
   the full formal derivative; no derivative formula is assumed.
3. `prescribed_derivative_filter_degree` proves
   $\deg D_{a,b}=2$ over a field when $2$, $R_0$, and $a$ are
   nonzero, by deriving the leading coefficient $2R_0a$.
4. `prescribed_bad_rescaling_card` proves that an arbitrary finite
   pool contains at most two nonzero $z$ with
   $F'_{za,z^{-1}b}(1)=0$. It derives the vanishing of the actual
   quadratic and applies the checked finite polynomial root bound.
5. `prescribed_good_rescaling` proves that any finite pool with
   more than two elements, all nonzero, contains a $z$ preserving
   the pair product and full completion value while making the full
   derivative nonzero. No successful choice is an input premise.

The first two identities hold over arbitrary commutative rings.
The last three hold over fields with the stated nonzero hypotheses;
they require no finiteness assumption on the field itself. The
second coefficient $b$ need not be nonzero for these finite claims,
although the actual source chooses both pair coefficients to be units.

The source specializes
$R=(Y+N)^{2r}(Y+t)\prod_{i\notin\{2,3\}}q_{C_i}$ and
uses three distinct nonzero squares $z=1,4,9$ at an auxiliary prime
$\ell\ge11$. Verification of that explicit pool, construction of a
nonsquare, prescribed character values, CRT lifts and prime acquisition
remain ordinary. The module preserves an input value $F(1)$; it does
not assume or prove the separate source step that makes this value
zero. Once that step is supplied, preservation and the nonzero
derivative give the claimed simple residue root.

Source laws, retained private-root fibers, global squareclass rank,
and every cost or probability statement remain outside this finite
core. No useful global-square relation or positive square-hit rate is
asserted.

The first cached check, session 81949, stopped at coefficient and
degree simplification in the third proof. Broad simplification had
expanded constant-polynomial products instead of applying their
coefficient and degree formulas. Restricting those simplifiers
changed no theorem statement and required no additional dependency.

The corrected check, session 69802, passed the new target and the
unchanged 293-module umbrella with exit zero, without warnings or
admissions. All five exported reports contain exactly `propext`,
`Classical.choice`, and `Quot.sound`.

Final source SHA-256:
`8aa9e8d9fe9daaaba4dda61df349071d91d446b39f69a9cced2f6c9a5ebb1a4c`.
The successful log is
`/private/tmp/wimmelbilder-prescribed-character-source-final-check.log`,
SHA-256
`4026fd75d5d3cb2ef9728e297565b3a88e6603dd87c0459b1a5860e0f53cf7fe`.
The initial failed log is retained at
`/private/tmp/wimmelbilder-prescribed-character-source-check.log`,
SHA-256
`3e292ccc5159812d7c95ccbc36b7da506fb7ea118cae8904afc0400ee07edce2`.

The checks used pinned Lean 4.35.0, the existing pinned package
artifacts and the existing derivative overlay. No numerical
experiment, dependency download or fresh dependency build was
performed during these checks.

After registration, the 294-module umbrella passed the umbrella-only
cached check with exit zero. The five unchanged proofs were not
rerun. The log is
`/private/tmp/wimmelbilder-stage343-registered-umbrella-check.log`,
SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
