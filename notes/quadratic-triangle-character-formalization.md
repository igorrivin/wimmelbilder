# Checked character identity on the actual triangle

[QuadraticTriangleCharacter.lean](../formalization/Wimmelbilder/QuadraticTriangleCharacter.lean)
checks the finite identity behind the real triangle entry in
[quadratic polygon acquisition](quadratic-polygon-character-acquisition.md).
The source uses an additive character $\chi:\mathbb Z\to R$ into an
arbitrary commutative ring. It adds opposite frequencies instead of
importing complex analysis or dividing by two.

The actual layer and triangle definitions are

$$
L_\chi(u)=\sum_{p=0}^{u}\chi(4p(u-p)),
\qquad T_\chi(C)=\sum_{u=0}^{C}L_\chi(u).
$$

The source constructs the equivalence

$$
\{(u,p):0\le p\le u\le C\}
\longleftrightarrow
\{(P,Q):P,Q\ge0,\ P+Q\le C\},
\qquad (u,p)\mapsto(p,u-p),
$$

with inverse $(P,Q)\mapsto(P+Q,P)$. It also proves that each layer's
integer phase equals the cast of the actual natural product $4p(u-p)$.
Thus the finite identity concerns the original triangle, not an assumed
change-of-variables formula or an independent pair of intervals.

Put $\chi^-(x)=\chi(-x)$ and define the actual prefixes

$$
A_\chi(n)=\sum_{k<n}\chi(4k^2),
\qquad B_\chi(n)=\sum_{k<n}\chi((2k+1)^2).
$$

Six checked constructions and statements establish:

1. The explicit triangle-index equivalence and both inverse laws.
2. The natural-coordinate product formula for every layer.
3. The even-layer identity

   $$
   L_\chi(2m)=2\chi(4m^2)\sum_{k=0}^{m}\chi(-4k^2)-\chi(4m^2).
   $$

4. The odd-layer identity

   $$
   L_\chi(2m+1)=2\chi((2m+1)^2)
      \sum_{k=0}^{m}\chi(-(2k+1)^2).
   $$

5. For every integer sequence $v_j$, the two actual lower triangular
   character sums fill the product of the two prefixes, with one extra
   copy of each diagonal entry. The diagonal equals one by the additive
   character axioms; no orthogonality or faithfulness premise is used.
6. With $e=\lfloor C/2\rfloor+1$ and $o=\lfloor(C+1)/2\rfloor$,

   $$
   T_\chi(C)+T_{\chi^-}(C)
   =2\bigl(A_\chi(e)A_{\chi^-}(e)
       +B_\chi(o)B_{\chi^-}(o)+C+1\bigr)
       -A_\chi(e)-A_{\chi^-}(e).
   $$

The even and odd layer formulas follow by explicit finite reindexing.
The final proof derives the parity split and the count $e+o=C+1$.
It includes $C=0$, where the odd prefix is empty. The theorem is
division-free and does not require a domain or an odd characteristic.

For the ordinary complex application, take
$\chi(x)=\exp(2\pi i\tau x/(4M))$. Opposite frequency is then complex
conjugation, $A_\chi(e)$ is the quadratic sum modulo $M$, and
$B_\chi(o)$ is the odd-square sum modulo $4M$. Taking real parts gives

$$
\Re T_C=|A_C|^2+|B_C|^2-\Re A_C+C+1.
$$

That analytic character instantiation and real-part specialization are
ordinary algebraic consequences, not additional statements compiled in
this module. Positive-axis subtraction, affine diamonds, weighted
triangles, incomplete-theta acquisition, precision, bit complexity and
the final Fourier readout all remain in the ordinary note. In particular,
the checked identity does not acquire any character sum by itself.

The final pinned target and unchanged registered umbrella passed in
session `50985`, with six standard axiom reports
(`propext`, `Classical.choice`, `Quot.sound`) and no warnings.
No numerical experiment or fresh dependency build was performed.

The registered 224-import umbrella then passed in session `3955`, exit 0,
using the pinned dependencies and the same checked source object.

Source SHA-256:
`42be053080f335c795940b5a25e144ccd95602391e5f7834df7e95215249c262`.
