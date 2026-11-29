# A checked finite core for the mixed-unit squareclass obstruction

[`MixedUnitSquareClasses.lean`](../formalization/Wimmelbilder/MixedUnitSquareClasses.lean)
checks the literal ring identities and characteristic-two numerator
calculation used in the
[mixed-unit squareclass argument](mixed-unit-square-classes.md).
It does not assume independence of the three defect numerators.

The first three reported statements work over any commutative ring:

1. `mixed_unit_lift_defect` derives

   $$
   (1+cx^2)-(1+cx)^2=-2(cx+dx^2)
   $$

   from the integer-compatible relation $2d=c(c-1)$.
2. `mixed_square_lift_difference` derives
   $(x+2y)^2-x^2=4(xy+y^2)$.
3. `mixed_three_defect_product` gives the exact expansion

   $$
   (1+2a)(1+2b)(1+2c)-1
   =2(a+b+c)+4(ab+ac+bc+2abc).
   $$

The fourth statement, `mixed_defect_denominator_clearing`, works in
characteristic two. From the actual inverse equations $xy=1$ and
$(x+1)z=1$, it proves that multiplication by $x^2(x+1)^2$ sends
$xz^2,y^2,z$ to $x^3,x^2+1,x^3+x^2$, respectively.

The remaining statements use the concrete coefficient ring
$\mathbb F_2=\mathrm{ZMod}(2)$. The defined numerator is

$$
 Q_{a,b,c}(X)=aX^3+b(X^2+1)+c(X^3+X^2).
$$

5. `mixed_defect_numerator_normal_form` rewrites it as
   $(a+c)X^3+(b+c)X^2+b$.
6. `mixed_defect_numerator_coefficients` reads its coefficients at
   indices zero, two and three as $b,b+c,a+c$.
7. `mixed_defect_numerator_zero_iff` derives that the numerator
   vanishes exactly when $a=b=c=0$.
8. `mixed_defect_numerator_degree` bounds its natural degree by three.
9. `mixed_odd_residue_septic_expansion` checks the actual reduction

   $$
   X((X^2+1)X^2(X^2+1))+1=X^7+X^3+1.
   $$

10. `mixed_septic_defect_divisibility_iff` proves that
    $X^7+X^3+1$ divides $Q_{a,b,c}$ exactly when all three
    coefficients vanish. The forward implication derives the
    contradiction between degrees seven and at most three; it does
    not take a quotient-independence premise.

The local no-zero-divisors instance for the two-element ring is proved
by its finite multiplication table. No field extension, number-field
square test or class group is represented by this source. Interpreting
the literal divisibility result in the quotient ring, identifying the
four residue-dependent defects, descending a field square root into
the local order, and deducing the seven nonsquare products remain
ordinary arguments. The CRT constructors, odd-index saturation
corollary, local root lifting, unramified extensions, class-group
conclusion, seed probabilities and all bit-cost claims also remain
outside these finite statements.

Validation: target and unchanged registered 253-module umbrella passed
in session `45992`, with exit zero and no warnings. The ten axiom
reports use only subsets of `propext`, `Classical.choice` and
`Quot.sound`. The log is
`/private/tmp/wimmelbilder-mixed-unit-square-classes-check.log`.
The check used pinned Lean 4.35.0 and existing package and derivative
overlay artifacts, with
`check_cached.MODULES=('MixedUnitSquareClasses',)`.
No numerical observation or fresh dependency build was performed.
The source SHA-256 is
`fcdec5b3c055e926f8d8fe49727557db571de4c67254e19cb712185996162f4a`.

Integration: registered as the 254th theorem-bearing module in both
the checker and umbrella. The updated umbrella passed in session
`1063`, exit zero, using the unchanged checked source artifact.
Log: `/private/tmp/wimmelbilder-squareclass-registered-umbrella-check.log`.
No numerical observation or fresh dependency build was performed.
