# Checked scope of the affine quadratic-norm selector

[`AffineNormSelector.lean`](../formalization/Wimmelbilder/AffineNormSelector.lean)
checks six finite algebraic statements used in the
[component-degree and reducibility selector](two-supported-component-degree.md).
It reuses the actual two-coordinate norm and multiplication in
[`MixedQuadraticNorm`](../formalization/Wimmelbilder/MixedQuadraticNorm.lean)
and the cached polynomial coefficient and degree libraries. It does not
import or assert a resultant algorithm.

For constant/linear coordinates $p=(p_0,p_1)$ modulo
$Y^2+bY+c$, the existing literal norm is

$$
 N(p)=p_0^2-bp_0p_1+cp_1^2.
$$

The new definitions are coordinate scaling $mp$, the affine pair
$p+tj$, its actual polar expression

$$
 B(p,j)=2p_0j_0-b(p_0j_1+p_1j_0)+2cp_1j_1,
$$

and the explicit quotient
$Q_t=Q_0+tB(p,l)+t^2M N(l)$.
The first four statements hold over arbitrary commutative rings,
including rings with zero divisors. The last two use a commutative
ring with no zero divisors.

## The six checked claims

1. `affine_norm_expansion` derives
   $N(p+tj)=N(p)+tB(p,j)+t^2N(j)$ by expanding the actual coordinates.

2. `affine_norm_supported_quotient` takes the literal varying pair
   $j=Ml$ and a verified representation $N(p)=1+MQ_0$. It derives
   $N(p+tMl)=1+MQ_t$. Both $N(Ml)=M^2N(l)$ and
   $B(p,Ml)=M B(p,l)$ are proved in the argument; neither is an
   input norm-divisibility oracle.

3. `affine_norm_polynomial_remainder` works over a polynomial
   coefficient ring. Given explicit quotient certificates
   $Q_0=MD_0+A_0$ and $B(p,l)=MD_1+A_1$, with
   $\deg A_0,\deg A_1<\deg M$, it derives the full identity

   $$
   N(p+tMl)=1+M\left(
      M(D_0+tD_1+t^2N(l))+(A_0+tA_1)\right)
   $$

   and $\deg(A_0+tA_1)<\deg M$. Here $t$ is embedded as a
   constant polynomial. This constructs an explicit degree-bounded
   remainder representation and absorbs the quadratic parameter term
   into the displayed multiple of $M$. It does not execute polynomial
   division or claim canonical remainder uniqueness in rings with
   zero divisors.

4. `affine_norm_component_product` takes actual coordinate pairs
   $p,q$ with $N(p)=\epsilon+MU$, $N(q)=\epsilon+MV$ and
   $\epsilon^2=1$. The previously checked literal multiplication law
   derives

   $$
      N(pq)=1+M\bigl(\epsilon(U+V)+MUV\bigr).
   $$

   The pair $pq$ here is `mixedPairMul`, not a supplied scalar
   product-norm conclusion.

5. `affine_norm_component_remainder` works in a polynomial domain.
   It combines those actual component norms with an explicit whole
   norm certificate $N(pq)=1+M(MD+A)$. Assuming
   $\deg A<\deg M$, $\deg U,\deg V\le2$ and $2<\deg M$,
   it proves

   $$
                  A=\epsilon(U+V),\qquad [Z^j]A=0\quad(j>2).
   $$

   The proof derives $M\ne0$, cancels $M$ from the two actual
   norm identities, proves $M\mid A-\epsilon(U+V)$, and uses
   the strict degree bound to force that difference to zero.
   The desired remainder equality or low-degree conclusion is not
   an input premise. In the application, claim 3 supplies the whole
   norm certificate with $A=A_0+tA_1$ after the actual component
   product is identified.

6. `affine_norm_parameter_unique` proves that if one actual slope
   coefficient $[Z^j]A_1$ is nonzero, two parameters for which
   $[Z^j](A_0+tA_1)=0$ must coincide. It derives the scalar
   cancellation from polynomial coefficient identities. It applies
   over the integers, without division or a field assumption.

All supplied quotient certificates are exact input representations,
not assumed filter conclusions. Zero coordinate pairs and zero
component quotient polynomials are allowed when their displayed
premises hold. The strict degree guard in claim 5 supplies nonzero
$M$. The nonzero slope guard in claim 6 is essential; the identically
vanishing affine system is not resolved by that theorem. There are
no new local instances.

## Ordinary mathematics outside this scope

The file does not establish the identification with polynomial
resultants, acquire the quotient certificates, or prove that source
coefficients have the required gaps. The source-specific factor-degree
bound, squarefreeness, trace slope formula, zero-slope classification,
even-pattern irreducibility, exact rational candidate, integer and
congruence tests, factorization, component eligibility, private-root
law and all complexity estimates remain ordinary arguments in the
linked selector note. No source admission probability or complete
factoring improvement is claimed by this finite core.

## Validation record

After registration, the updated 272-module umbrella was checked alone
in session 93976 and exited zero. The sealed target was not rerun.
The log is /private/tmp/wimmelbilder-affine-norm-registered-umbrella-check.log,
with SHA-256
cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef.

The final source SHA-256 is
`b3ab3d4b4696e364e4a9887da8d2dcbcbd9ef9db59c34b070b77ffd81cad033e`.
Cached-check session **62763** exited zero after checking this target
and the unchanged registered **271-module umbrella**. The checker
used the pinned Lean 4.35.0 executable, pinned existing package
artifacts and the existing derivative overlay; its local `MODULES`
override contained only `AffineNormSelector`. No registry was edited.

The durable final log is
`/private/tmp/wimmelbilder-affine-norm-selector-final-check.log`,
SHA-256
`60e96d96283b82dae383fa4aa898469f1fb4c37bb77b2eaa6d741074ba2a511e`.
Its six reports use only standard axioms:

- Expansion, supported quotient and component product: `propext`,
  `Quot.sound`.
- Polynomial remainder, component remainder and parameter uniqueness:
  `propext`, `Classical.choice`, `Quot.sound`.

There are no warnings or admissions in the successful check. No fresh
dependency build, dependency fetch, numerical observation or experiment
was performed.

The initial session **76032** failed at an elaboration heartbeat limit
in the scalar polynomial-degree calculation. Replacing that calculation
with the cached `degree_smul_le` identity changed no theorem statement
or mathematical premise. The failed log is retained at
`/private/tmp/wimmelbilder-affine-norm-selector-check.log`, SHA-256
`ba46e32c82b066124812a693559dd86a0ceff99b1d665a5d097cf926e7313799`.
Only the successful final session above is a validation claim.
