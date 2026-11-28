# Checked progress for restricted residual normalization

[ResidualNormalizationPotential.lean](../formalization/Wimmelbilder/ResidualNormalizationPotential.lean)
checks the finite numerical progress argument used in the
[restricted normalizer acquisition bound](shared-residual-acquisition-bound.md).
It does not verify the Python producer or evaluate any retained inverse query.

For a supplied state, let $P$ be its width-weighted output incidence mass
and $R$ its active descriptor count. The checked potential is

$$
                         \Psi(P,R)=2P+R.
$$

The interpretation of these two natural numbers is supplied by the ordinary
implementation argument. The module does not define descriptor masks or
compute their output population counts.

## 1. Structural steps decrease the potential

`residual_potential_mass_drop` proves

$$
 P'<P,\quad R'\le R+1
       \quad\Longrightarrow\quad \Psi(P',R')<\Psi(P,R).
$$

A one-unit incidence-mass drop pays for a possible one-object increase.
This covers the numerical interface for a strict modulus drop or a
partial-vector fusion. `residual_potential_object_drop` separately proves

$$
 P'\le P,\quad R'<R
       \quad\Longrightarrow\quad \Psi(P',R')<\Psi(P,R).
$$

The second rule matters for equal-query merging whose output supports are
disjoint: its mass can stay unchanged even though two objects become one.
A constant reduction also satisfies a structural rule. The combined theorem
`residual_potential_structural_step` accepts either pair of inequalities.

Half-turn orientation, the one simultaneous endpoint tightening, and a
final retain event need not decrease this potential. Initial input
acquisition can increase it, so the trace bound starts after the supplied
family has been installed. The ordinary algorithm proof separately bounds
these administrative passes and the input work.

## 2. Exact partial-vector fusion loss

Let the common output support have size $g$, and the two disjoint
remainders have sizes $r_A,r_B$. Write the old width as $t+1$.
`complementary_fusion_mass_balance` checks the natural-number identity

$$
 (t+1)\bigl((r_A+g)+(r_B+g)\bigr)
 =\bigl((t+1)(r_A+r_B)+tg\bigr)+(t+2)g.
$$

Thus the mass loss is exactly $(t+2)g$, or $(m+1)g$ in old-width notation
$m=t+1$. No truncated subtraction is used. The strict-loss theorem allows
an arbitrary unchanged external mass. With $g>0$ and an object increase of
at most one, `complementary_fusion_potential_drop` proves strict potential
progress.

This is numerical accounting for supplied support sizes. The semantic
coefficient identity is checked separately in
[ComplementaryLiftFusion.lean](../formalization/Wimmelbilder/ComplementaryLiftFusion.lean).
The producer's actual restriction to old widths at least two gives a
positive lower child width; the accounting identity itself also holds at
$t=0$.

## 3. Finite traces and administrative steps

For any supplied natural-valued trace $v_0,\ldots,v_n$ with a strict drop
at every step, `strict_nat_trace_budget` proves the stronger remaining-budget
inequality

$$
                              n+v_n\le v_0.
$$

`residual_structural_trace_budget` instantiates it with $\Psi(P_i,R_i)$
and the two structural transition rules. If the initial supplied family
satisfies $P_0\le R_0qm$, `residual_structural_step_bound` gives

$$
                         n\le2R_0qm+R_0.
$$

Empty traces and zero initial potential are included.

`marked_nat_trace_budget` also permits arbitrary unmarked administrative
steps. It assumes the potential is nonincreasing at every transition and
strictly decreasing at each marked transition, and proves

$$
       \#\{i<n:\text{marked}(i)\}+v_n\le v_0.
$$

It does not bound the number or work of unmarked steps. The restricted
producer's normalized flag and its rule that arithmetic normalization
restarts only at a smaller width supply the separate ordinary bound on
those steps. Likewise, the interval-piece bound, arithmetic bit costs,
key/index operations and immutable certificate history are established in
the ordinary acquisition note, not by the potential theorem alone.

## 4. Verification scope

The pinned checker verifies this new module and the registered umbrella.
The imports are cached finite-sum, ring-normalization and natural-number
arithmetic dependencies. The ten printed theorem axiom sets are subsets of
`propext`, `Classical.choice`, and `Quot.sound`. There are no custom axioms,
`sorry`, or `native_decide`. No numerical observations or dependency builds
are performed.

A bounded number of structural events does not imply that a terminal
inverse-counting problem is cheap. The positive result is polynomial
acquisition for the explicitly restricted producer, whose omitted dyadic
expansion and arbitrary mask grouping would require a new analysis.
