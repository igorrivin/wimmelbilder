# The checked exceptional-rectangle bound

[ReflectedSpanBound.lean](../formalization/Wimmelbilder/ReflectedSpanBound.lean)
formalizes the geometric algebra used in
[negation-orbit-sparse-readout.md](negation-orbit-sparse-readout.md), Section 2.
It proves that two supplied reflected-span bounds force the rectangle to
have a singleton axis and at most two consecutive odd points on the other
axis, once the endpoint interpretation is supplied. The exclusion criterion
and the full sparse-readout theorem remain ordinary proofs.

For integer endpoints define

$$
 W=a_1b_1-a_0b_0,\qquad
 W'=(H-a_0)(H-b_0)-(H-a_1)(H-b_1).
$$

The checked polynomial identity is

$$
                      W+W'=H((a_1-a_0)+(b_1-b_0)).
$$

It needs no ordering or parity hypotheses. Now supply $H>0$, integral
half-diameters $d_A,d_B$, and

$$
 a_1-a_0=2d_A,\qquad b_1-b_0=2d_B,
 \qquad W,W'\le2H-4.
$$

If $d_A+d_B\ge2$, nonnegativity of
$H(d_A+d_B-2)$ contradicts the sum of the two width bounds. Therefore
$d_A+d_B\le1$. With $d_A,d_B\ge0$, integrality leaves exactly

$$
                     (d_A,d_B)\in\{(0,0),(0,1),(1,0)\},
$$

and the total actual diameter is at most two. The module checks the sum
bound, the three-way classification, and this diameter conclusion.

For the intended application, the cells are nonempty consecutive sets of
odd integers in the lower half of a modulus $M=2H$. Their half-diameters
are nonnegative integers. An odd-endpoint span of width at least $M-2$
contains every odd residue class modulo $M$; excluding an odd phase thus
supplies $W\le M-4$. Applying this to the rectangle and its reflection
gives the checked premises. The residue-coverage statement itself, and
the interpretation of diameter zero/two as one/two odd points, are
ordinary arguments rather than additional formal declarations.

The three reported theorem names are
`reflected_product_span_width_sum`,
`reflected_span_half_diameter_bound`, and
`reflected_span_small_rectangle`.
Applicable ancestor and formalization `AGENTS.md` paths were checked;
none were present. The target and registered umbrella, now 121 modules,
passed the pinned cached checker with exit zero on the first run. The
ring identity reports `propext` and `Quot.sound`; the other two reports
also include `Classical.choice`. No numerical observation or fresh
dependency build occurred.

The module does not formalize lower-grid refinement, the complementary
arc argument, masked-root compatibility, global independence of the
remaining orbit parameters, or the compiler's work bound. Those are the
separately reviewed ordinary proof in the sparse-readout note. The checked
core is the substantive restriction that reduces the exceptional
opposite-exclusion case to a rectangle with at most two points.
