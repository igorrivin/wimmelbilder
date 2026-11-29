# Checked arbitrary-anchor quadratic compilation

[QuadraticNormCompiler.lean](../formalization/Wimmelbilder/QuadraticNormCompiler.lean)
checks the literal two-coordinate compiler and a constructed polynomial
inverse certificate used by the ordinary
[shared quadratic norm search](shared-quadratic-norm-search.md).
It extends the earlier
[MixedQuadraticNorm.lean](../formalization/Wimmelbilder/MixedQuadraticNorm.lean)
from its specialized odd-product input to arbitrary finite coefficient
lists. The existing multiplication and two-root norm identities are
reused rather than assumed again.

## Definitions and seven checked claims

Work over any commutative ring $R$. A finite constant-first coefficient
list defines the actual anchor polynomial recursively by

$$
 A_{[]}=0,\qquad A_{a::L}=a+X A_L.
$$

Let $D=X^2+bX+c$. The compiler starts with $(V,U)=(0,0)$ and, when
prepending a coefficient $a$, updates

$$
                 (V,U)\longmapsto(a-cU,\ V-bU).
$$

It also constructs a polynomial quotient, starting at zero and using

$$
                         Q\longmapsto XQ+U.
$$

Here $U$ on the right is the old linear coordinate. The compiled scalar
is the existing literal expression

$$
                          \mathcal N=V^2-bVU+cU^2.
$$

1. `quadratic_horner_initial` checks the empty state and the actual
   single-coefficient state, zero quotient, and norm $a^2$.
2. `quadratic_horner_reduction` proves for every coefficient list

   $$
                          A=QD+UX+V.
   $$

   The quotient and coordinates are the defined recursions. No
   remainder, divisibility, degree, or oracle conclusion is supplied.
3. `quadratic_horner_eval` derives $A(z)=V+Uz$ whenever the literal
   equation $z^2+bz+c=0$ holds in the ring.
4. `quadratic_horner_norm_step` proves the actual scalar update

   $$
   \mathcal N_{a::L}
     =a^2+a\bigl(-bV+(b^2-2c)U\bigr)+c\mathcal N_L.
   $$

   This is a derived identity for the initialized compiler, retaining
   the cancellation in the apparent square of its remainder.
5. `quadratic_compiler_root_product` takes two elements with
   $r+s=-b$ and $rs=c$, derives both quadratic-root equations, and
   proves

   $$
                           A(r)A(s)=\mathcal N.
   $$

   Coincident roots are allowed and both occurrences are retained.
   The statement does not assume a resultant or final norm identity.
6. `quadratic_compiler_conjugate_identity` defines the explicit
   conjugate polynomial

   $$
                     S=e(V-bU-UX)
   $$

   and proves the unconditional polynomial identity

   $$
                   AS+D\bigl(eU^2-QS\bigr)=e\mathcal N.
   $$

   Scalars in this display are embedded as constant polynomials.
7. `quadratic_compiler_unit_certificate` uses only the literal scalar
   equation $e\mathcal N=1$ to construct polynomials $S,T$ with

   $$
                            AS+DT=1.
   $$

   Its witnesses are the preceding $S$ and $T=eU^2-QS$. Thus a verified
   unit value of the computed scalar gives an actual integral Bezout
   certificate, rather than a supplied coprimality assertion. Evaluating
   this identity at an anchor root gives an inverse for the quadratic
   atom; no denominator inversion is introduced.

The statements allow rings with zero divisors and arbitrary finite
coefficient lists, including empty lists, trailing zero coefficients,
and constant anchors. They require neither a monic anchor nor division
by two. The source introduces no local instances. The polynomial
definitions use Lean's noncomputable polynomial representation; no
machine-cost statement is inferred from that designation.

## What remains ordinary

The identification of $\mathcal N$ with a Sylvester resultant over the
integer coefficient ring remains ordinary mathematics, using the
two-root formula after passing to a splitting field. The module does
not import the uncached resultant or matrix-determinant APIs.

The shared bivariate coefficient table, its total degree bound, the
leading coefficient in the linear parameter, and all coefficient-height
bounds remain outside this core. So do serialization of a general
polynomial into its coefficient list, acquisition of all fixed-constant
integer solutions, Sturm subdivision, integer or rational factorization,
and their bit costs. The coefficient-list polynomial itself and its
constructed quotient identity are the actual formal input and output.

There is no assertion that compatible atoms are acquired jointly, that
a resulting field has a required signature or unit rank, or that a
sampling or factoring rate improves. Finite-field source laws, CRT
root fibers, field-component extraction, and expected-work conclusions
remain in the ordinary source and acquisition notes.

## Validation

Source SHA-256:
`6fc1bc9dc418bb04e189002d4e8d00cf9c77a3872b2da19a13403d527923b674`.
Cached check session **67105** exited **0**, checking the new target
and then the unchanged registered **263-module umbrella**. All seven
saved `#print axioms` reports use only subsets of `propext`,
`Classical.choice`, and `Quot.sound`. There were no warnings or
admissions, no dependencies built or fetched, and no numerical
observations.

An earlier draft check required explicit quadratic parameters in one
rewrite and ordered evaluation simplification in another proof. Those
elaboration repairs did not alter the statements.

The durable log is
`/private/tmp/wimmelbilder-quadratic-norm-compiler-check.log`, SHA-256
`6441511322ee6556ec4e2a5bdeafa98771771ae9768b70940af38dbb9a5954a5`.
This validation precedes registration in the shared umbrella.

After registration, the updated **265-module umbrella** was checked
against the already compiled sources. Session **76178** exited **0**.
The registration log is
/private/tmp/wimmelbilder-quadratic-catalogue-registered-umbrella-check.log,
SHA-256
cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef.
The compiler source was unchanged; this check elaborated only the
updated umbrella and did not repeat the completed target check.
