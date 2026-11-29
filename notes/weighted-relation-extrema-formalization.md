# Checked finite weighted-relation extrema

[`WeightedRelationExtrema.lean`](../formalization/Wimmelbilder/WeightedRelationExtrema.lean)
checks five finite identities and ordered consequences used in the
[canonical normalized-source rank proof](normalized-seed-relation-rank.md).
The only import is the already cached `NormMarginCells` module.
The first two statements hold in a commutative ring; the remaining
three hold in an arbitrary linearly ordered field.

All sums below are over an actual finite set $S$. The arrays
$m_i,q_i,l_i,\delta_i$ and scalars $D,L$ are supplied data,
not abstract names for a claimed rank or injectivity conclusion.

## Five checked claims

1. `weighted_relation_recenter` expands the actual relation sum:

   $$
   \sum_i m_iq_il_i
     =c\sum_i m_il_i+\sum_i m_i(q_i-c)l_i.
   $$

   This is proved by finite-sum distribution and the literal
   ring identity in each coordinate.

2. `weighted_relation_defect` expands the degree-weighted
   defect, again coordinate by coordinate:

   $$
   \begin{aligned}
   \sum_i m_i(q_i-c)(Dl_i-\delta_iL)
    ={}&D\sum_i m_iq_il_i-L\sum_i m_i\delta_iq_i\\
       &-c\left(D\sum_i m_il_i-L\sum_i m_i\delta_i\right).
   \end{aligned}
   $$

3. `weighted_relation_no_positive_max` assumes $m_i>0$,
   $D>0$, and the four actual equations

   $$
   \sum_i m_i\delta_i=D,\quad
   \sum_i m_i\delta_iq_i=0,\quad
   \sum_i m_il_i=L,\quad
   \sum_i m_iq_il_i=0.
   $$

   For a coordinate $j$ with $q_j>0$, suppose every other
   coordinate satisfies $\delta_iL<Dl_i$. The theorem proves
   that not all $q_i\le q_j$.

   The proof first derives an index with $q_i<q_j$: otherwise
   the degree-balanced sum would be $Dq_j>0$. The literal
   defect sum from claim 2 is zero, but every term would be
   nonpositive and that index would make one term strictly
   negative. No strict aggregate sum or extrema-exclusion
   conclusion is supplied as a premise.

4. `weighted_relation_no_negative_min` proves the corresponding
   exclusion when $q_j<0$. It applies claim 3 to the actual
   array $-q_i$, recomputing both finite relation sums and
   reversing the coordinate inequalities. Neither the maximum
   nor the minimum is assumed to exist by this statement.

5. `weighted_relation_single_bad_coordinate` uses actual
   indices $k,b\in S$ with $b\ne k$, a positive coordinate
   $q_j$, and a negative coordinate $q_k$. Assume

   $$
   m_i\ge0,\quad m_k=1,\quad L>0,\quad
   q_k\le q_i\le q_j,
   $$

   and the two literal logarithm-sum equations
   $\sum m_il_i=L$, $\sum m_iq_il_i=0$.
   Every row value except those at $b$ and $j$ is nonnegative.
   If $b\ne j$, require $l_b\ge-L$; the diagonal $l_j$
   has no sign or lower-bound assumption. Finally suppose

   $$
                             l_k>(m_b+1)L.
   $$

   The theorem derives a contradiction. It erases the actual
   indices $k,b$ from the finite sum, bounds the remaining
   terms individually, and uses $m_k=1$ to get

   $$
   \sum_i m_i(q_i-q_j)l_i
       \le m_b(q_j-q_k)L-(q_j-q_k)l_k.
   $$

   Recentring by claim 1 then contradicts $q_kL<0$.
   The diagonal term is literally zero, so it is handled
   separately even if its row value is negative.

   The case with no bad off-diagonal entry is included by
   taking $b=j$. Then the conditional lower-bound premise
   is empty, and the proof derives the zero diagonal term
   directly. In the ordinary seed application $m_j=1$;
   the sufficient threshold becomes $l_k>2L$, which follows
   from the stronger available $|k_j(\beta_i)|>7>4$.

## Application and limits

In the ordinary argument, the arrays are multiplicities,
normalized raw exponents, polynomial degrees, and logarithms
at one actual embedding. The scalar $L$ is $\log2$. The two
sum equations follow from the actual torsion relation and the
factor product equal to $-2$. Degree balance follows directly
from the normalized unit exponents; a valuation oracle is not
needed.

For a linear extremum the ordinary root estimates supply
$\delta_iL<Dl_i$. For the seed maximum, claim 5 uses the
actual opposite seed index of multiplicity one and the
unique potentially small linear factor. Its multiplicity
and the ordinary opposite-factor bound give the strict
threshold. If that linear factor is absent, the $b=j$
specialization above applies. Thus the checked diagonal
guards match the actual negative logarithm at the selected
seed root.

The file does not prove the existence of the relevant
embeddings, Rouché's theorem, the intermediate-value root
locations, logarithmic estimates, torsion absolute values,
existence of positive and negative extrema, or independence
of the number-field units. The full $g=s+h$, zero projected
seed rank, source law, retry consequence and cost statements
remain ordinary results. There is no probability or runtime
wrapper, no new local instance, and no admitted proof.

## Validation record

Final source SHA-256:
`a390366f87fd94588f2757ea7f35402930569e1652e9a80c54861297edd37841`.

The first cached check, session **32251**, exited zero on the
initial target and unchanged **285-module umbrella**. Its source
had four unnecessary-`simpa` warnings. Independent review also
identified an overly restrictive application hypothesis in
claim 5: it had incorrectly required the actual diagonal row
value to be nonnegative. The theorem was valid, but that
premise was not supplied by the intended seed embedding.

The final source excludes the diagonal from that hypothesis,
treats its literal zero term separately, and permits $b=j$
without a lower bound on the diagonal. The four style warnings
were removed. This was a genuine statement/proof change, so
the changed target and unchanged 285-module umbrella were
checked again in session **73147**, which exited zero.

The final durable log is
`/private/tmp/wimmelbilder-weighted-relation-extrema-check.log`,
SHA-256
`a1aa8048d39d08660d55fe3f8bb2c25ace8741188a49d81ee0fd066a6caabff0`.
It contains five clean reports, each exactly `propext`,
`Classical.choice`, and `Quot.sound`, and successful target
and umbrella completion. There are no final warnings or errors.

The preserved initial log is
`/private/tmp/wimmelbilder-weighted-relation-extrema-initial-check.log`,
SHA-256
`af0eac7d567aa6bb9b7037b8a71e39c64fc93388b5932cb03a82d415fe89b8c6`.
Both checks used only the pinned existing Lean executable,
existing package artifacts and derivative overlay. The local
`MODULES` override contained only `WeightedRelationExtrema`.
No shared registry edit, dependency fetch, fresh dependency
build, numerical experiment or unchanged-target rerun occurred.
