# Checked scope of the prime-helper parameter selector

[`PrimeHelperSelector.lean`](../formalization/Wimmelbilder/PrimeHelperSelector.lean)
checks eight finite polynomial statements supporting the
[component selector](prime-helper-component-selector.md) and the
[supplied-interpolant continuation](boundary-helper-source-design.md).
It imports the already checked `AffineNormSelector` and uses the
cached polynomial coefficient and degree libraries. It does not
formalize the source-specific nondegeneracy, root geometry or unit rank.

The original five interfaces use the literal completion

$$
                    F_t=1+B(Y)(Y+t)H(Y).
$$

Its two supplied actual factors have the form
$\epsilon+BU$ and $\epsilon+BV$, where $\epsilon^2=1$.
The symbols $R,S$ below are polynomials accompanied by exact
quotient certificates for division of $H,YH$ by $B$. Their strict
degree bounds are supplied; the factor-linked remainder equality
and its low-degree conclusion are derived. Three further exports
allow an actual polynomial offset $A$, with

$$
                      F_t=1+B\bigl(A+(Y+t)H\bigr).
$$

In the supplied-interpolant application, $A$ is acquired by monic
division of the seed interpolant minus one by $B$. The finite core
takes the actual polynomial $A$ and its division certificates;
it assumes no unit, source or acquisition conclusion about it.

## The five preserved zero-offset statements

1. `prime_helper_factor_product` expands the actual two factors
   and derives

   $$
   (\epsilon+BU)(\epsilon+BV)
       =1+B\bigl(\epsilon(U+V)+BUV\bigr).
   $$

   The only signed-constant premise is $\epsilon^2=1$. The
   statement holds over every commutative coefficient ring.

2. `prime_helper_affine_remainder` starts with the exact
   polynomial certificates

   $$
                   H=BQ+R,\qquad YH=BQ_1+S,
                   \qquad\deg R,\deg S<\deg B.
   $$

   It constructs the actual quotient and affine remainder:

   $$
       (Y+t)H=B(Q_1+tQ)+(S+tR),\qquad
                             \deg(S+tR)<\deg B.
   $$

   This is an identity over commutative coefficient rings,
   including rings with zero divisors. It does not execute
   polynomial division or assume canonical remainder uniqueness
   in such a ring.

3. `prime_helper_factor_quotient` works over a commutative
   coefficient ring with no zero divisors. From $B\ne0$, the
   actual factorization

   $$
       1+B(Y+t)H=(\epsilon+BU)(\epsilon+BV),
   $$

   and claim 1, it cancels $B$ to derive

   $$
                      (Y+t)H=\epsilon(U+V)+BUV.
   $$

   The desired quotient identity is not an input premise.

4. `prime_helper_factor_remainder` combines that actual
   factorization and the certificates in claim 2, with
   $\deg U,\deg V\le d<\deg B$ for a natural number $d$.
   It proves

   $$
            S+tR=\epsilon(U+V),\qquad
                         [Y^j](S+tR)=0\quad(j>d).
   $$

   The strict degree guard first derives $B\ne0$. The proof
   then derives divisibility of $S+tR-\epsilon(U+V)$ by $B$
   and a strictly smaller degree, which forces that difference
   to vanish. No low-degree remainder conclusion is supplied.

5. `prime_helper_factor_candidate` works over any field,
   in particular over the rational coefficient data used by the
   selector. Under the same actual factorization and division
   certificates, choose $j>d$ with
   $([Y^j]R,[Y^j]S)\ne(0,0)$. It derives both

   $$
             [Y^j]R\ne0,\qquad
                       t=-\frac{[Y^j]S}{[Y^j]R}.
   $$

   Thus a nonzero constant equation with zero slope excludes
   the factorization, and a nonzero slope forces the explicit
   candidate. The affine equation comes from claim 4, rather
   than being assumed. There is no second generic affine
   uniqueness theorem duplicating `AffineNormSelector`.

## Three actual offset generalizations

6. `prime_helper_offset_affine_remainder` takes the literal
   certificates

   $$
          H=BQ+R,\qquad A+YH=BQ_1+S,
          \qquad\deg R,\deg S<\deg B.
   $$

   It derives the actual identity and strict degree bound

   $$
      A+(Y+t)H=B(Q_1+tQ)+(S+tR),\qquad
                              \deg(S+tR)<\deg B.
   $$

   This statement holds over any commutative coefficient ring.

7. `prime_helper_offset_factor_remainder` combines those
   certificates with the actual offset factorization

   $$
       1+B\bigl(A+(Y+t)H\bigr)
                    =(\epsilon+BU)(\epsilon+BV).
   $$

   Over a coefficient ring without zero divisors, and with the
   same degree guards as claim 4, it derives
   $S+tR=\epsilon(U+V)$ and every high-coefficient equation.
   A private lemma cancels $B$ from the actual factorization;
   the divisibility and strict-degree argument then forces the
   remainder equality. The offset does not become a supplied
   low-degree remainder conclusion.

8. `prime_helper_offset_factor_candidate` uses that actual
   offset factorization to derive the explicit field candidate
   $t=-[Y^j]S/[Y^j]R$ and nonzero slope whenever $j>d$ and
   the coefficient equation is nontrivial. It includes the
   zero-slope, nonzero-constant exclusion exactly as claim 5.

The original five exported statements retain their exact types.
Their four zero-offset proofs are short $A=0$ specializations;
the factor-product proof is unchanged. The generalized divisibility,
degree and candidate arguments each occur once in the source.
No generic coefficient-uniqueness theorem is duplicated.

Constant polynomials, zero quotient polynomials, $d=0$, and zero
remainder polynomials are allowed whenever the literal premises
hold. Polynomial degree uses its usual bottom value at zero.
There are no new local instances, admitted proofs or numerical
decisions.

## Ordinary conclusions outside this core

The file does not prove that helper evaluations of an arbitrary
irreducible factor have one common sign, acquire the two-factor
description, or derive its component degree bounds. The ordinary
Descartes nondegeneracy argument, the all-parameter
[constant-interpolant irreducibility theorem](boundary-helper-factor-geometry.md),
and the guaranteed nonzero slope at $h=3s/2+1$ for a supplied
interpolant are not checked here. Neither are the reciprocal-coefficient modular filter,
integer and congruence tests, rational factorization, candidate
bit lengths or running time.

The separate [helper-rank proof](prime-helper-relation-acquisition.md)
uses real embeddings and a logarithm matrix. No real-root count,
helper independence, exact relation acquisition, source law,
readout probability or admission frequency from that proof is
attributed to this finite module. The quotient certificates are
ordinary acquired monic-division data in the application.

## Validation record

The original five-claim source SHA-256 was
`607bdaf63f1064623ab46798259e1d7ca78910930773b301965f7896d51d099a`.
Its first cached check, session **38215**, exited zero after
checking this target and the unchanged registered **282-module
umbrella**. Its local `MODULES` override contained only
`PrimeHelperSelector`; no shared registry was edited.

The durable log is
`/private/tmp/wimmelbilder-prime-helper-selector-check.log`,
SHA-256
`7b15f30c783408972586927d38c0e4fb5ac076dcbf2c3e670239613c0af74cb5`.
All five printed theorem reports contain exactly the standard
axioms `propext`, `Classical.choice`, and `Quot.sound`.
The log contains no warnings or errors.

The check used the pinned existing Lean 4.35.0 executable,
existing package artifacts and the existing derivative overlay.
No dependency fetch, fresh dependency build, experiment or
numerical observation was performed. There was no failed target
attempt or unchanged-target rerun in that validation sequence.

After registration, session **23080** exited zero checking only
the updated **283-module umbrella**, with an empty local target
override. The unchanged successful source was not rerun. Its log is
`/private/tmp/wimmelbilder-prime-helper-selector-registered-umbrella-check.log`,
SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.

The approved offset generalization changed the source to SHA-256
`b1ef8c78e1a463089a742174cbf823e826cb7623528b8fb1b2fa2847857138c1`.
Its first changed-target check, session **74224**, exited zero
after checking this target and the unchanged registered
**283-module umbrella**. There was no failed offset attempt.
The log is
`/private/tmp/wimmelbilder-prime-helper-selector-offset-check.log`,
SHA-256
`3644cee40c14721963b462a3ed31c3b1cd8e8b90ac130e5c8c070c48353434b3`.
All eight reports contain exactly `propext`, `Classical.choice`,
and `Quot.sound`; there are no warnings or errors. The same
pinned cached workflow was used, with no dependency fetch,
fresh dependency build, numerical observation or registry change.
The earlier five-claim and registration records above describe
their historical source version and are not substituted for this
changed-target check.
