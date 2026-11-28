# Reusing one shared tensor for every one- and two-bit restriction

The [producer](../code/shared_boundary_moments.py) extends the
[eight-state contraction](shared-boundary-tensor.md) without reevaluating
either cubic polynomial. It obtains 29 moments and all 99 assignments of
at most two unary pins on the seven observed bits. The
[saved result](../code/results/shared-boundary-moments-checks.json) binds
the earlier local tables and their source acquisition. The
[independent replay](shared-boundary-moments-audit.md) checks every count,
including a separately charged literal comparison after production.

## Exact shared moments

Let $X$ be the common zero set of the two acquired boundary equations.
Define
\[
 Z=|X|,\qquad M_i=\sum_{x\in X}x_i,\qquad
 M_{ij}=\sum_{x\in X}x_ix_j\quad(i<j).
\]
The number of required moments is $1+7+\binom72=29$. The declared query
family consists of one unpinned query, fourteen unary assignments, and
four assignments for each of the twenty-one distinct pairs: 99 in total.
These are all chosen before contraction, without selecting favorable
pins from the outcomes.

For one bit, $C_1=M_i$ and $C_0=Z-M_i$. For two bits,
\[
 C_{11}=M_{ij},\quad C_{10}=M_i-M_{ij},\quad
 C_{01}=M_j-M_{ij},\quad C_{00}=Z+M_{ij}-M_i-M_j.
\]
[RestrictedMoments](../formalization/Wimmelbilder/RestrictedMoments.lean)
checks the corresponding additive identities, so the statements apply
to natural counts without an implicit convention about negative or
truncated subtraction. It also checks the diagonal identity and the
shared-separator product for cross-private mixed moments. Acquiring the
local tables and running this Python program are separate checks.

The separator is $(x_1,x_2,x_3)$; the private pairs are $(x_0,x_4)$
and $(x_5,x_6)$. For each side and each of its eight separator states,
the prior result already stores a four-bit validity mask. Its four
private assignments are indexed by $a_0+2a_1$. Intersecting that mask
with binary masks $1010$, $1100$ and $1000$ and taking population counts
gives the two first-private moments and their product moment. The empty
moment reuses the original scalar table.

For any global subset $J$ of size at most two, split it into separator,
left-private and right-private indices. Its moment is
\[
 M_J=\sum_s\left(\prod_{i\in J\cap S}s_i\right)
                 A_{J\cap A}(s)B_{J\cap B}(s).
\]
Both factors use the same $s$. In particular, a cross-private mixed
moment is a product of conditional first moments followed by the shared
sum; it is not a product of independently summed first moments.

## Recorded work and result

The new preprocessing performs 48 mask intersections and 48 population
counts. Sixteen additional population counts validate the reused empty
moments. There are 29 moment plans and 232 separator-plan visits;
separator pins permit 154 conditional products and 154 accumulation
additions. The code records 156 separator-bit tests. Recovering the 99
queries then uses 21 additions and 91 subtractions, besides table reads
and parity extraction. No new cubic or full-domain assignment evaluation
occurs in production.

The total is still 84. The first moments in bit order are
\[
 (42,42,42,42,42,44,36).
\]
Unary query counts range from 36 to 48; two-bit counts range from 16 to
25. No query is empty, and 28 of the 99 counts are odd. This is the
84-word boundary relaxation, so odd counts do not invoke the original
two-factor isolation theorem. The experiment demonstrates exact reuse
across the required query shapes, not a new factor readout.

All 64 local subset counts fit in three bits each. Of those entries,
48 are newly constructed. The 29 global moments and 99 materialized
query counts use a conservative eight bits per count, excluding indices
and record structure. The producer also saves 232 optional contribution
entries, each bounded by five bits. These are packed coefficient bounds,
not measured Python memory. Reading, validation, serialization and the
already paid source acquisition remain separately accounted for.

For general observed dimension $\alpha$ and $R$ retained separator
states, all first and second moments have $O(R\alpha^2)$ coefficient
work once the necessary conditional local moments are supplied. This
does not bound their acquisition. Large private truth tables or a
growing separator may dominate the total cost. The present private
pairs have only four assignments each.

## Reproduction

```sh
python3 code/shared_boundary_moments.py --output code/results/shared-boundary-moments-checks.local.json
python3 code/check_shared_boundary_moments.py --output code/results/shared-boundary-moments-audit.local.json
```

The independent auditor does not import the producer. It reconstructs
the earlier masks by 64 local polynomial evaluations, recomputes the
moments and restricted conditional counts, and finally uses a separate
128-word literal audit to compare all 29 moments and 99 queries. That
audit work is not included in the producer's zero-new-evaluation claim.
