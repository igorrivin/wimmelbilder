# Checked parity-section numerator invariant

[BinomialCartierNumerator.lean](../formalization/Wimmelbilder/BinomialCartierNumerator.lean)
checks the actual polynomial update used in the
[Cartier-section note](binomial-cartier-sections.md). Its parity section
is defined by a finite sum over the polynomial's actual coefficients:
retain exponent $k$ when $k\bmod2=b$, and replace it by $k/2$.

The six checked statements prove:

1. For every polynomial $A$ over a commutative ring,
   $2(\Lambda_bA)(1)=A(1)+(-1)^bA(-1)$.
2. With the actual update
   $P'=\Lambda_b(P(1+X)^d)$ and $d>0$,
   $2P'(1)=2^dP(1)$.
3. If two is a unit, cancellation gives
   $P'(1)=2^{d-1}P(1)$.
4. Starting at the actual constant polynomial one and applying these
   updates along any supplied Boolean digit sequence gives
   $P_r(1)=2^{r(d-1)}$.
5. Every resulting value at one is a unit when two is a unit.
6. In a nontrivial ring, $1-X$ consequently does not divide any of
   those actual iterated numerator polynomials.

The iteration theorem has no assumed recurrence for a supplied scalar:
it unfolds the concrete polynomial parity-section construction.
Neither a field nor absence of zero divisors is required. The only
cancellation uses the explicit unit hypothesis on two, as applicable
to an odd modulus.

The formal-series quotient identity, coefficient-halving target,
degree bounds, general-stride finite-difference formula and operation
counts remain ordinary in the linked note. The module does not claim
that the numerator's coefficients or final constant term have already
been acquired. It does not apply the unit argument to singular strides,
and it supplies no lower bound for arbitrary scalar contraction.

The pinned target check and unchanged registered umbrella passed in
session `78365`, with six standard axiom reports and no warnings or
fresh dependency build. An earlier check stopped on numeral and
exponent normalization; the corrected proofs have the same statements.
No numerical observation was executed.

The registered umbrella with 208 imports passed in session `32463`,
reusing the separately checked targets without a fresh dependency build.
