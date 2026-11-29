# Checked finite collar Gram volume

[`CollarGramVolume.lean`](../formalization/Wimmelbilder/CollarGramVolume.lean)
checks the actual integer statistic used in
[collar Gram refinement](collar-gram-refinement.md). For any finite index
type $I$ and coordinates $P,Q:I\to\mathbb Z$, it defines

$$
 v_i=(1,P_i,Q_i),\qquad G_{rs}=\sum_{i\in I}(v_i)_r(v_i)_s,
 \qquad \Gamma=\det G.
$$

Here the determinant is the explicit six-term determinant of the actual
$3\times3$ array, defined in the source. No imported matrix determinant,
rank, or Cauchy--Binet theorem is assumed. The triangle determinant is
also defined from the actual coordinates:

$$
 \Delta(a,b,c)=(P_b-P_a)(Q_c-Q_a)-(Q_b-Q_a)(P_c-P_a).
$$

The five public statements are:

1. `collar_gram_six_moments` derives the formula in the six actual sums
   $M_{rs}=\sum_iP_i^rQ_i^s$, $r+s\le2$:

   $$
   \Gamma=M_{00}M_{20}M_{02}+2M_{10}M_{01}M_{11}
       -M_{00}M_{11}^2-M_{20}M_{01}^2-M_{02}M_{10}^2.
   $$

2. `collar_gram_ordered_triples` proves

   $$
                 6\Gamma=\sum_{a,b,c\in I}\Delta(a,b,c)^2.
   $$

   Its proof expands actual finite products and reindexes cyclic and
   swapped triples. The determinant-sum identity is the conclusion,
   rather than a hypothesis about a supplied matrix or kernel.
3. `collar_gram_nonneg` derives $\Gamma\ge0$ over the integers.
4. `collar_gram_zero_iff` derives $\Gamma=0$ if and only if every actual
   ordered triple has zero triangle determinant.
5. `collar_gram_zero_common_line` takes two distinct actual points
   $a,b\in I$ and $\Gamma=0$, and constructs their common line:

   $$
   (Q_b-Q_a)P_i+(P_a-P_b)Q_i
     =(Q_b-Q_a)P_a+(P_a-P_b)Q_a\quad\text{for every }i\in I.
   $$

   It also proves that the two line coefficients are not both zero.

No positivity, boundedness, or injectivity assumption is made about
the coordinates. Empty index types and repeated points are allowed;
different indices with the same coordinates retain their multiplicity.
Repeated-coordinate triples contribute their actual zero determinants.
The common-line theorem separately requires two distinct coordinates,
so it does not manufacture a line from an empty or singleton set.
For an actual finite candidate set, use its subtype as the index type.
Passing from ordered triples to unordered three-element subsets is
ordinary combinatorics, not an additional checked statement here.

The source does not acquire the six moments. Polygon decomposition,
the mixed-floor recurrence, its bit complexity, bounds on coordinate
or output heights, and the actual affine-leaf algorithm remain ordinary.
The correlated random-offset law, finite-offset discrepancy, and any
expected tree-size estimate are also outside this module. In particular,
the finite identity does not turn the weighted triple survival sum into
an acquired quantity or prove a factoring-time bound.

Validation: pinned cached target plus unchanged registered umbrella
session `47431` completed with exit 0 and no warnings. All five axiom
reports contain exactly `propext`, `Classical.choice`, and `Quot.sound`.
No numerical observation or fresh dependency build was performed.
