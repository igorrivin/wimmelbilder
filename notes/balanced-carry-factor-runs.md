# Balanced carry-tree acquisition: declared comparison

The new compiler acquires an exact balanced tree and records each completed
node's term count, profile and interface correction. The experiment tests
this public representation and its cost; it does not assume an additive
size recurrence. The [proof and implementation](balanced-carry-tree-path.md)
separate the domain ledger from actual scopes and short-circuited work.

## Declaration and policy

The [declaration](../code/results/balanced-carry-factor-declaration.json)
was saved before one complete forty-trial execution. Public inputs,
source recipes, class/source/trial budgets and labels match the
[common-hull suite](common-hull-factor-runs.md). The order semantics change:
ascending/descending sorts residual leaves by chosen original source
index. Both use midpoint interval trees and increasing private-variable
IDs. There is no post-preprocessing global affine refresh and no eager
signature index. These are declared algorithm changes, not a comparison
isolating only one instruction.

All interface acquisition, profile calculations, plans and audit snapshots
are charged to the existing allowance. No additional profile-magnitude
cap is imposed. The source was frozen before the declaration and there
was no tuning, restart or discarded declared trial. Before declaration,
the audit identified one missing DEFAULT_CAPS re-export; only that import
changed. No factor trial had run at that point. Primitive synthetic tests
and independent audit work are additional and disclosed separately.

The [result](../code/results/balanced-carry-factor-runs.json) has SHA256:

    87e0872873df9ab28cac30fc0b0ad3a0e59984239943a2cd2b518e54fcdb56ef

| Source / leaf order | Returns / 10 | Contraction steps | Moment steps | Term products |
|---|---:|---:|---:|---:|
| Disjoint / ascending | 1 | 28,188,250 | 289 | 7,096 |
| Disjoint / descending | 2 | 27,449,786 | 623 | 6,384 |
| Overlapping / ascending | 1 | 28,911,627 | 289 | 7,644 |
| Overlapping / descending | 1 | 29,081,354 | 289 | 5,685 |

Five runs return verified factors: all four at N=1517, and the descending
disjoint run at N=2257. The largest successful input is twelve bits.
There is no newly successful labelled policy relative to the common-hull
baseline's nineteen returns, although the labels now have the different
order meaning above. The wider declared inputs remain capped.

Total counted work is 113,632,507: 113,631,017 contraction and 1,490
moment steps. There are 26,809 term products and forty source builds with
3,879,096 separately recorded source charges. The thirty-five caps occur
at twenty-nine joins, four private eliminations and two planning steps.
No capped result exports a boundary. These work counters are declared
proxies, not full machine bit-operation or wall-clock measurements.

## What the completed nodes show

The saved traces contain 1,269 completed nodes, including 587 internal
joins. They contain 150 completed private-elimination records; the work
counter reaches 151 because an additional operation may be charged before
its enclosing record caps. Completed nodes and partial work are kept
separate.

For each completed internal node, the child and output profiles include
both T and Φ. Thus the following ratios are directly reproducible:

$$
             \frac{T_{\rm out}}{T_A+T_B},\qquad
             \frac{\Phi_{\rm out}}{\Phi_A+\Phi_B}.
$$

The largest recorded term ratio is 48/11, at N=32881, overlapping source,
ascending leaf order, node24: T_out=96 and T_A+T_B=22. Its acquired
interface variation bound is one. The largest profile ratio is 27/2,
at N=17947, overlapping source, descending order, node26, with T_out=128
and Φ_out=1458. The largest completed output list has129 terms and profile
2315, at N=67591, overlapping source, ascending order, node18.

These maxima concern completed nodes before the declared stops. They
are not bounds on uncompleted nodes, arbitrary inputs, random seeds or
unobserved tails. No mean-size recurrence or fixed-input success law is
estimated by averaging these two deterministic orders. Their purpose is
to expose the actual acquired objects and the joins at which the current
implementation spends its allowance.

The run charges 176,633 Gaussian pair tests, including 175,334 early
union-rank rejections. It installs 1,271 nonparallel merges. Audit-row
snapshots alone charge 6,228,863 coefficient-bit proxy units. A larger
arithmetic boundary representation or a different acquisition schedule
must include such work when comparing complexity.

## Verification and next representation

The [independent audit](balanced-carry-tree-audit.md) reconstructs the
ownership plan from source scopes, exact interface traces, child products,
normalization and private projections. It checks whole small node and
boundary functions, every saved trial, all completed-node statistics and
public empty-class/square/preflight controls. Capped work remains
inconclusive, with no boundary substituted for the missing contraction.

The [large raw incidence runs](large-carry-incidence-plans.md) measure a
separate exact acquisition primitive at the saved 2048/4096-bit inputs.
They do not extend the complete factor-return range of this dense tree.

The [prefix-family theorem](carry-prefix-amalgamation.md) shows why the
next recurrence should not require a small profile everywhere: certain
exact arithmetic marginals have short disjoint prefix tensors and cheap
sampling despite exponential minimum Φ. A public randomized schedule or
richer shared representation still needs a proved bound on its actual
expected size/work and factor readout. The current frozen deterministic
experiment supplies auditable node data for that next construction.
