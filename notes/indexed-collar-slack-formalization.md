# Checked indexed slack for the original midpoint collar

[`IndexedCollarSlack.lean`](../formalization/Wimmelbilder/IndexedCollarSlack.lean)
checks the actual rational boundary conversion used in the
[original collar critical step](polynomial-critical-step.md). It imports
the existing tangent and secant definitions, but uses the original
single **midpoint tangent**, rather than the maximum of endpoint tangents.

For rational inputs put

$$
a=\frac{Ad}{K},\qquad b=\frac{A(d+1)}K,\qquad c=\frac{a+b}{2},
\qquad E=NK\bigl(A(2d+1)-KP\bigr),\qquad F=A^2d(d+1)Q.
$$

The actual mask is defined by

$$
a\le P<b,\qquad \frac{N(2c-P)}{c^2}\le Q
\le\frac{N(a+b-P)}{ab}.
$$

Six statements are checked.

1. `indexed_collar_tangent_formula` derives the actual lower boundary
   as $4E/[A^2(2d+1)^2]$.
2. `indexed_collar_secant_formula` derives the actual upper boundary
   as $E/[A^2d(d+1)]$.
3. `indexed_collar_source_iff` proves that $a\le P<b$ is equivalent
   to $Ad\le KP<A(d+1)$ when $K>0$.
4. `indexed_collar_vertical_iff` proves that the two vertical inequalities
   are equivalent to

   $$
   0\le4(E-F)\le A^2Q.
   $$

   This follows by clearing the actual positive denominators and using
   $(2d+1)^2=4d(d+1)+1$; the desired slack condition is not a premise.
5. `indexed_midpoint_collar_iff` combines the source and vertical
   equivalences for the defined mask.
6. `indexed_collar_aligned_slack` proves the exact polynomial identity

   $$
   E\big|_{K=At,\ d=tP}-F\big|_{d=tP}
   =(At)\bigl((At)P+A\bigr)(N-PQ).
   $$

The boundary formulas and vertical/full-mask equivalences require
$A,K,d>0$. No positivity assumption on $N,P,Q$ is needed for these
algebraic statements. The source equivalence requires only $K>0$.
The final polynomial identity has no sign or nonzero hypotheses and
does not divide by a product defect or a factor of $N$.

The ordinary application substitutes $d=K+j$, restricts $0\le j<K$,
and intersects with odd integer sources, the cofactor box and a requested
prefix. Those restrictions may be conjoined to the proved equivalence.
The source does not prove integer bin ownership, fine-scale isolation,
semiprime uniqueness, or an interval-to-divisor-prefix compiler. It also
does not count the indexed family: the common slack still contains the
nonlinear term $d(d+1)Q$. Exact lattice acquisition, the external signed
tensor evaluator, approximation or probability laws, and all complexity
bounds remain ordinary arguments outside this module.

Validation: pinned cached target plus unchanged registered umbrella
session `95478` completed with exit 0 and no warnings. All six axiom
reports contain exactly `propext`, `Classical.choice`, and `Quot.sound`.
No numerical observation or fresh dependency build was performed. The
local check log is `/private/tmp/wimmelbilder-indexed-collar-slack-final-check.log`.
Registered umbrella-only session `25492` subsequently completed with
exit 0, importing all 235 theorem-bearing modules. The target source
was unchanged.
