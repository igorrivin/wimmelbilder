# Checked arithmetic for the cubic square construction

Source: [CubicSquareConstruction.lean](../formalization/Wimmelbilder/CubicSquareConstruction.lean).
The ordinary constructor and its scope are in
[cubic-square-construction.md](cubic-square-construction.md).

This module checks the actual coefficient formulas, polynomial
identities and guarded square-root formulas used by the cubic
construction. It does not assume a final square-root identity, a
factorization oracle, or a success-probability bound.

## Ten reported statements

The following four statements hold over any commutative ring, including
rings with zero divisors.

1. **cubic_square_factorization** proves

   $$
   (ax^3+rx^2+sx+1)(-ax^3+rx^2-sx+1)
                   =-(a^2x^6+cx^2-1)
   $$

   from $r^2=2as$ and $c=s^2-2r$. Both cubic factors and the sextic
   are literal definitions in the source.
2. **cubic_square_polynomial_defect** derives the more direct identity

   $$
   (x^2+c+r)^2-(x^2+c)(x+s)^2
                     =-2s(x^3+cx-a)
   $$

   from the same coefficient equations.
3. **cubic_square_integer_parameters** substitutes the actual integer
   polynomials

   $$
   r=6t,\qquad s=6At^2,\qquad c=36A^2t^4-12t
   $$

   and proves $Ar^2=6s$ and $c=s^2-2r$. Its commutative-ring
   statement includes the integer specialization and requires no
   division.
4. **cubic_square_modular_identity** derives

   $$
                      (r+\sigma)^2=\sigma(u+s)^2
   $$

   from $r^2=2u\sigma s$ and the two actual expressions
   $c=\sigma-u^2=s^2-2r$.

The remaining six statements hold over a field. The hypotheses are
explicit, so the source does not silently divide in a composite ring.

5. **cubic_square_field_parameters** proves $r^2=2(3/A)s$ for
   the initialized polynomials when $A\ne0$, retaining the second
   coefficient identity.
6. **cubic_square_initialized_factorization** applies the first identity
   to those actual polynomials with $a=3/A$ and $A\ne0$.
7. **cubic_square_at_cubic_root** proves

   $$
             \left(\frac{x^2+c+r}{x+s}\right)^2=x^2+c
   $$

   from the coefficient equations, the literal cubic equation
   $x^3+cx=a$, and $x+s\ne0$.
8. **cubic_square_quotient_readout** proves

   $$
                      \left(\frac{r+\sigma}{u+s}\right)^2=\sigma
   $$

   from the actual modular coefficient equations and $u+s\ne0$.
9. **cubic_square_bad_denominator** proves that those same coefficient
   equations, $\sigma\ne0$, and $u+s=0$ imply $3u^2+c=0$.
   It derives $r+\sigma=0$ from the squared identity using the
   field's absence of zero divisors. This implication is not
   asserted for arbitrary nonreduced composite rings.
10. **cubic_square_one_parameter_initializer** uses

    $$
    y=\frac{(t-1)^2+1}{2},\qquad v=\frac{t^2}{2},\qquad w=ty
    $$

    and the explicitly constructed values
    $r=u^2w$, $s=uv$, $\sigma=u^2y^2$. When $2\ne0$ in the
    field, it proves both $r^2=2u\sigma s$ and
    $\sigma-u^2=s^2-2r$ by actual substitution.

The expressions are identities at arbitrary ring or field arguments;
the module does not introduce a number field or a quotient-polynomial
model. Applying the ring identities modulo $N$, or applying the field
identities to each prime factor and using CRT, remains an ordinary
specialization. The field statements allow small-characteristic
degeneracies except where the displayed nonzero hypotheses exclude
them; their ordinary application uses characteristic zero or the
stated odd-prime source.

## Scope outside the finite core

Irreducibility and signature of the constructed cubic, classification
of every square case, common ideals, the identification of the
sextic factors with the selected number field, modular equation
solvability counts, parameter acquisition, private-root fibers,
gcd exits, expected work and complete factoring costs are ordinary
arguments. The initializer is an explicit algebraic map; it does
not assert that its outputs have an independent private-root law
after their parameters are exposed.

Likewise, a square root of the unit $(x^2+c)/x^2$ follows from the
checked cubic-root formula by division by a nonzero $x$, but this
module does not package it as a claim about an acquired field unit
or a supplied modular evaluator.

## Validation

The final target and unchanged registered 254-module umbrella check passed in
session **73992**, exit code zero, using pinned Lean 4.35.0 and
existing package/derivative overlay artifacts. All ten reported
statements use only subsets of the standard axioms propext,
Classical.choice and Quot.sound. There are no warnings or admitted
proofs. The durable log is
/private/tmp/wimmelbilder-cubic-square-construction-check.log.
No fresh dependencies or numerical experiments were used.

Integration: the source was registered as the 255th theorem-bearing
module in both the checker and umbrella. The updated umbrella passed
in session `1621`, exit zero, with the unchanged checked source.
Its log is `/private/tmp/wimmelbilder-cubic-square-registered-umbrella-check.log`.
