# Reciprocal quadratic products: finite formalization scope

The checked source is
[ReciprocalQuadraticProduct.lean](../formalization/Wimmelbilder/ReciprocalQuadraticProduct.lean).
It proves the actual finite product transformation and two scalar
inequalities used by the reciprocal diagonal argument. It does not
establish that a source completion is diagonal, has a particular
signature, or fails an admission condition.

Let $R$ be a commutative ring and let $y\in R^\times$ be an actual unit.
Write

$$
 z=y-y^{-1},\qquad w=y+y^{-1},\qquad
 k_c(x)=x^2+cx-1.
$$

The first theorem derives both identities

$$
 k_c(y)=y(z+c),\qquad
 k_c(-y^{-1})=(-y^{-1})(z+c).
$$

For a finite index set $S$ and any coefficients $c_i$, put

$$
 H(x)=\prod_{i\in S}k_{c_i}(x),\qquad
 A(z)=\prod_{i\in S}(z+c_i),\qquad s=|S|.
$$

The second theorem derives the literal products

$$
              H(y)=y^s A(z),\qquad
              H(-y^{-1})=(-y^{-1})^s A(z).
$$

The third checks the reciprocal branch itself. The actual inverse
of $-y^{-1}$ is $-y$, their product is one, their difference is
$z$, and their sum is $-w$. No inverse-selection or branch-invariance
conclusion is supplied as a premise.

For $s=2n$, the fourth theorem uses these products and the actual
unit inverse to prove the two evaluations of the displayed even
diagonal expression:

$$
 \begin{aligned}
 y^s+H(y)(y^2+ty+1)
       &=y^s\bigl[1+y(w+t)A(z)\bigr],\\
 (-y^{-1})^s+
     H(-y^{-1})\bigl[(-y^{-1})^2-t y^{-1}+1\bigr]
       &=y^{-s}\bigl[1+y^{-1}(w-t)A(z)\bigr].
 \end{aligned}
$$

All four theorems hold in arbitrary commutative rings, including zero
divisors and the trivial ring. Repeated coefficient values and empty
finite sets are allowed. The even theorem uses the literal equality
$|S|=2n$; it does not infer a source's parity or allowable shift.

The last two theorems are over an ordered field and derive finite
inequalities. First, for $y>0$ and $A\le-1$, the two brackets

$$
 1+y(y+y^{-1}+t)A,\qquad
 1+y^{-1}(y+y^{-1}-t)A
$$

cannot both be nonnegative. The proof multiplies them by the actual
positive weights $y^{-1}$ and $y$. Their sum is exactly
$(y+y^{-1})(1+2A)<0$, contradicting nonnegativity. The bound
$A\le-1$ is explicit; the theorem does not replace it by $A<0$.

Second, for $y\ne0$, the actual reciprocal pair satisfies

$$
 \bigl(1+y^2B\ge0\ \text{and}\ 1+y^{-2}B\ge0\bigr)
                  \quad\Longrightarrow\quad 1+B\ge0.
$$

Multiplying the second premise by $y^2$ derives $y^2+B\ge0$.
If $B<-1$, this forces $y^2>1$, making the first bracket negative.
This theorem does not need $y>0$. It proves the scalar consequence
used in the lower odd shift; the odd completion's polynomial
normalization remains an ordinary algebraic step.

These are the six reported statements. Their application to
sum-of-squares interpolation, forced relative exponents, integer
sign tests for $A(z)$, surviving shift ranges, whole-polynomial
nonnegativity, field components, source laws and bit costs remains
ordinary mathematics. No such application is assumed as a claimed
conclusion of the finite core. There are no new instances or numerical
certificates.

After registration, the updated 271-module umbrella was checked alone
in session 73108 and exited zero; the sealed target was not rerun.
Its log is
/private/tmp/wimmelbilder-reciprocal-registered-umbrella-check.log,
SHA-256
cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef.

The initial validation used the pinned cached checker on this target and the
unchanged registered 270-module umbrella. The first check, session
`13166`, exited zero. All six axiom reports use only subsets of `propext`,
`Classical.choice` and `Quot.sound`. There were no warnings, admissions,
fresh dependency builds or numerical experiments. The durable log is
`/private/tmp/wimmelbilder-reciprocal-quadratic-product-check.log`, with
SHA-256 `6a473b76c254311b0d9476af73f30a6724a3d02bbaff7a6aad06dbd448dc1f9d`.
The checked source SHA-256 is
`bd293c648621ab5667e92ad635a5372becc85e244ba6ea5e8652a95718acd1eb`.
