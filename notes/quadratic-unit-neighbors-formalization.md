# Checked arithmetic for quadratic unit neighbors

The file [QuadraticUnitNeighbors.lean](../formalization/Wimmelbilder/QuadraticUnitNeighbors.lean)
checks the finite arithmetic used by the ordinary
[quadratic neighbor search](quadratic-unit-neighbor-search.md).
It imports the existing two-coordinate quadratic algebra in
[MixedQuadraticNorm.lean](../formalization/Wimmelbilder/MixedQuadraticNorm.lean).
It does not formalize the real quadratic order's unit classification or
the complete search algorithm.

Write

$$
 h_c(X)=X^2+cX+1,
 \qquad h_{c,a,b}(X)=(X+a)(X+c+b)+1,
$$

and

$$
 R(c,a,b)=(a+b)^2+ab(c+b)(a-c).
$$

The ten reported statements establish the following actual operations.

1. `neighbor_shifted_remainder` derives
   $h_{c,a,b}-h_c=(a+b)X+a(c+b)$.
2. `neighbor_resultant_norm` derives that $R$ is the norm of this
   linear remainder in the quadratic algebra $X^2+cX+1$.
3. `neighbor_resultant_root_product` proves
   $h_{c,a,b}(r)h_{c,a,b}(s)=R$ from the actual root data
   $r+s=-c$ and $rs=1$. It supplies the concrete two-root product
   underlying the monic quadratic resultant formula; it does not import
   or assert a general polynomial-resultant library theorem.
4. `neighbor_conjugate_inverse` constructs the inverse coordinates of
   $v+uX$ when an actual scalar inverse $e$ of its norm is supplied:
   the inverse is $e(v-cu-uX)$. The product is proved to be $(1,0)$.
5. `neighbor_resultant_normalization` derives

   $$
   R(c,gA,gB)=g^2\bigl(V^2-cUV+U^2\bigr),
   \qquad U=A+B,\quad V=A(c+gB).
   $$

6. `neighbor_pair_interpolant` gives the literal division-free
   interpolant when $e(V^2-cUV+U^2)=1$:

   $$
   P=eA(UX+cU+gU^2-V),\qquad F=X+h_cP.
   $$

   It proves both $F-X=h_cP$ and

   $$
   F-(X+gA)=h_{c,gA,gB}\,eA(UX+cU-V).
   $$

   Thus in the integer norm-$\pm1$ case the displayed integral
   polynomial supplies both remainders. The formal statement is an
   identity of actual polynomial expressions evaluated at an arbitrary
   ring element; no interpolation oracle is assumed.
7. `neighbor_recovery_iff` proves that $B=U-A$ gives $V=A(c+gB)$
   exactly when $gA^2-(c+gU)A+V=0$.
8. `neighbor_gcd_resultant_normalization` computes
   $g=\gcd(a,b)$, $A=a/g$, and $B=b/g$ using actual integer division,
   and proves the normalization formula. The gcd is nonnegative;
   negative offsets are retained. The zero pair is included by the
   total integer operations.
9. `neighbor_normalized_norm_iff` derives the equivalence between
   normalized norm $e$ and $R=e g^2$ when $(a,b)\ne(0,0)$.
   No signed norm conclusion is assumed. Specializing $e=1$ or $-1$
   supplies the two cases used by the ordinary search.
10. `neighbor_discriminant_iff` proves, for integer $g\ne0$,

    $$
    gA^2-(c+gU)A+V=0
    \quad\Longleftrightarrow\quad
    (2gA-c-gU)^2=(c+gU)^2-4gV.
    $$

The ring identities are valid over arbitrary commutative rings, including
rings with zero divisors. Only the gcd normalization and discriminant
cancellation are specialized to the integers. No local instances or
global algebraic structures are introduced.

The converse from existence of an arbitrary integer interpolant to
$R=\pm g^2$, primitive-coordinate coprimality, the full order-unit
classification, unit-exponent bounds, neighbor completeness and output
bounds remain ordinary mathematics. The module also leaves integer
square-root acquisition, polynomial degree and monicity requirements
for a whole family, global compatibility, raw-square base sampling, private-root
probabilities, and all computational costs outside its claims.

## Validation

Source SHA-256:
`b1d2ac8cd104bc91aed58591f93c6dd74ab6686ead132c16921e6ccaf4c3c03c`.
Cached check session **11750** exited **0**, checking the changed target
and then the unchanged registered **258-module umbrella** with the
pinned Lean executable and existing dependency overlay. All ten saved
`#print axioms` reports use only subsets of `propext`,
`Classical.choice`, and `Quot.sound`; there were no warnings or admissions.
No dependency was built or fetched, and no numerical observation was run.

The durable log is
`/private/tmp/wimmelbilder-quadratic-unit-neighbors-check.log`, SHA-256
`becbe8e800fabbe67f3ac29c23407a8678fabbb2f51aa7a7576c2efc9cfe1b5b`.
This check predates registration of the new module in the shared umbrella.

After registration, the unchanged source also passed integration in the
259-module umbrella, session **29576**, exit **0**. That check elaborated
the updated umbrella using the existing cached targets; it did not rerun
or rebuild unrelated source files. Its log is
`/private/tmp/wimmelbilder-quadratic-neighbors-registered-umbrella-check.log`.
