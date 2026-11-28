# Checked finite lower bound for a residual menu

[ResidualMenuLowerBound](../formalization/Wimmelbilder/ResidualMenuLowerBound.lean)
checks a finite numerical inequality used by the all-origin score
argument. Its inputs are supplied piece sizes and score bounds. It does
not formalize the geometric translation argument or assert a lower bound
on the time needed to evaluate the represented parity.

## Cartesian partitions

For any finite families of natural numbers $(a_i)$ and $(b_j)$,
including empty families, the checked inequality is

$$
 \sum_i\sum_j\min(a_i,b_j)
             \ge\min\left(\sum_i a_i,\sum_j b_j\right).
$$

The proof starts from
$\min(a,b+c)\le\min(a,b)+\min(a,c)$, extends it to a finite sum,
and applies the resulting inequality twice. These steps are
`min_add_le_min_add_min`, `min_sum_le_sum_min`, and
`cartesian_min_sum_lower_bound`.

`residual_score_sum_lower_bound` gives the general interface: if a
supplied score $c_{ij}$ satisfies $c_{ij}\ge\min(a_i,b_j)$ for every
retained pair, its total obeys the same bound. No positivity of the
individual sizes is required for these numerical statements.

## The zero-overlap menu

Under the explicit hypothesis $a_i\le R$, the module also checks

$$
 1+\min\bigl(R,\min(a_i,\min(b_j,a_i+b_j))\bigr)
                    =1+\min(a_i,b_j).
$$

This is `zero_overlap_menu_score`. In an application where every
boundary alternative is $a_i+b_j$, repeated identical alternatives in
the finite menu may be removed. The complete summed menu bound is
`zero_overlap_menu_sum_lower_bound`.

When applying this formula to an implementation that omits empty
rectangles, the indices are its actual nonempty source and target pieces.
If either family is empty, the two total masses have minimum zero and
the finite inequality still applies. The generic pointwise-score theorem
also allows zero scores for empty pairs.

## Ordinary all-origin geometric application

For the specific translated profile, suppose the odd masks satisfy
$I\subseteq J\subset[0,M/4)$, $M=2^m$, $m\ge3$. Put
$a=|I|$, $b=|J\setminus I|$, and suppose
$a\le R=2^{\lceil m/2\rceil-1}$.

The following geometric facts are ordinary arguments, not claims of the
new Lean module. Folding modulo $M/2$ after an even translation is
injective on $J$, so the two residual masks have sizes $a,b$. Translating
back places the source in $I\cup(I+M/2)$ and the target in
$(J\setminus I)\cup((J\setminus I)+M/2)$. Their saturations under
identity, negation, half-turn, and negated half-turn are disjoint: the
four images of each first-quarter odd point occupy distinct quarters.
Thus all four catalogue overlaps vanish.

Splitting those masks into ordinary intervals is a genuine disjoint
partition on each side. The emitted rectangles form their full Cartesian
product. Every source-piece size is at most $a\le R$, so the checked
finite inequality then gives

$$
                         h_{\mathrm{top}}(v)\ge\min(a,b)
$$

for every origin of that specified profile policy. Translation back
before applying the catalogue is essential; negation is not silently
applied as a symmetry of the translated inverse map.

Consequently no origin is admitted by a proxy budget below $\min(a,b)$.
This statement concerns the supplied residual menu and its additive
score. It does not bound actual residual-evaluator running time from
below, rule out cancellation across different residuals, or preclude a
different representation or sampler. Applying it to a factor-prefix
class requires its mask geometry and a superpolynomial lower bound on
$\min(a,b)$; later small prefixes are not excluded by this argument.

## Verification

The new module and registered umbrella passed the pinned cached Lean
checker. Printed axioms are at most `propext`, `Classical.choice`, and
`Quot.sound`. There are no custom axioms, `sorry`, or `native_decide`.
No numerical experiments or fresh dependency builds were run.
