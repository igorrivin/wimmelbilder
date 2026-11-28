# Balanced carry tensor tree: independent audit

The balanced tree passes the independent correctness audit. Every private
coordinate has the required unique owner, the returned boundary agrees
with literal parity summation, and all forty declared public trials replay
exactly. This particular schedule is slower under the declared limits:
five policies return verified factors, compared with nineteen in the
common-hull baseline. Its node traces expose the profile growth that a
polynomial acquisition theorem would have to control.

Reproduce with:

```sh
python3 code/check_balanced_carry_tree.py
```

The checked record is `code/results/balanced-carry-tree-audit.json`;
the separate development-work ledger is
`code/results/balanced-carry-tree-audit-development.json`. The auditor binds
its own source, the producer and reference sources, the declaration, and
the measured results. Previous experiment records are only read and bound;
their arithmetic is not rerun.

## Ownership, chart, and local semantics

The plan tests cover 19,814 exhaustive configurations with up to three
live coordinates and four leaves, plus 128 configurations with gaps in
the live coordinate labels. Independent interval construction checks the
midpoint tree and assigns a private coordinate to the smallest interval
containing all its actual leaf occurrences. An unused private coordinate
belongs to the root; a protected coordinate has no private owner, including
when absent from all terms. The empty source list has one identity root.

The suite separately checks 918 coordinate traces, 512 acquired interface
bounds, and 513 profiles. Coordinate trace means intersection of an
equation space with the allowed coordinate-form space. The reference uses
a transposed coefficient kernel, rather than deleting forbidden columns
or repeating the producer's dependency-tag algorithm.

There are 1,076 complete contractions on 269 systems under both source
policies and both leaf orders. These include 126 carry sources, 128
fixed-seed generic witnessed systems, and fifteen named regressions. The
carry sources have 40,032 literally checked assignments. The integrated
tests check 3,364 chart assignments, 5,024 original words outside the chart
image, and 16,340 restrictions on at most two protected bits.

Named cases distinguish a free protected bit from a free private bit,
force a private coordinate shared across distant leaves, retain an unused
protected coordinate, and exercise affine preprocessing with missing
coordinate labels and original factor pins. They also test that a final
join is required even when no private coordinate remains. The empty
identity root preserves protected freedom and cancels when a free private
bit is summed.

For the small systems, every completed node is compared with literal
evaluation of its original source factors followed by summation over
exactly its owned subtree coordinates. This gives 52,732 node assignments
and 44,260 node boundary values, in addition to the final-boundary tests.
The chart remains the initial preprocessing chart throughout; no later
global chart change is assumed.

## Independent node algebra and profile checks

The auditor implements a separate common-hull streaming reference using
independent row reduction and equation-space intersections. It reconstructs
every consistent product, pre-projection coalesced list, and private
projection in each published node. Its own literal controls cover 320
coalescence lists and 256 projected lists. The producer's coalescer is not
used to justify the producer's node results.

For a nonempty list of ranks $r_i$, the checked profile is

$$
\Phi=\sum_i2^{R-r_i},\qquad R=\max_i r_i.
$$

The auditor recomputes the complete rank histograms and exact integer
profiles. Each private projection and subsequent coalescence has
nonincreasing profile. At an internal node it independently derives the
coordinate traces, their common core, and the acquired overlap bound.
It checks every consistent pair's rank and overlap, and verifies

$$
\Phi_{\rm raw}\le 2^{\omega}\Phi_A\Phi_B.
$$

Both the observed overlap spread and its acquired upper bound are checked.
The exact output ratio $\Phi_{\rm out}/(\Phi_A+\Phi_B)$ is recorded without
assuming an additive recurrence.

All 1,269 completed nodes in the public records are independently checked,
including 587 internal nodes and 150 published private projections. Their
17,797 consistent raw products are reconstructed. All 1,271 recorded
nonparallel merges are verified as equation-space identities: 425 nested
and 846 intersecting. Source transport is checked for 2,876 acquired
certificates, using 126,272 witness-image assignments.

The largest observed term ratio is $48/11$, at the interval $[11,17)$
for $N=32881$, overlap source, ascending leaf order. The largest profile
ratio is $27/2$, at $[12,18)$ for $N=17947$, overlap source, descending leaf
order. The largest completed output contains 129 terms and the largest
profile is 2,315; the largest rank spread is seven. These are observations
from completed nodes, including nodes inside ultimately capped trials.
They neither establish a uniform constant recurrence nor exclude one
with a different bound or schedule.

## Caps and early zero

Every step limit below a 639-step completion is tested, giving 639 capped
calls. They cover input, preprocessing, witness transport, source lists,
planning, leaves, interfaces, joins, private projections, and boundary
output. Five additional controls exercise variable, equation, list,
product, and coefficient limits; seven malformed calls are rejected.
Every capped result lacks a boundary answer.

Published node events form a completed postorder prefix. A zero subtree
can terminate its ancestors without publishing them, and its remaining
private sums need not run. A cap can occur after charging a node or
projection but before publishing its snapshot. The audit allows precisely
these differences between attempted-work counters and completed-event
counts; it does not treat partial work as a completed boundary. In the
public run the private-elimination counter is 151 while 150 projections
have published records.

## Public replay and numerical scope

All forty input/source/order policies are replayed with exact equality of
statuses, descriptors, traces, decisions, and work counters. Each completed
boundary and requested moment agrees at every factor word with an
independent integer reference. Ten such references use 17,888 divisions;
their factors are used only by the auditor and are never supplied to the
compiler. All thirty-five capped calls have no boundary and trigger no
moment readout.

The source, class, and trial limits match the common-hull baseline. The
order labels have different meanings: here they sort leaves by the chosen
original source index, while private coordinates are always eliminated
in increasing order at their owner. The baseline labels describe private
elimination order. Thus the comparison is between declared policies, not
a claim that the underlying elimination schedules coincide.

| Policy | Verified returns | Contraction steps | Moment steps |
| --- | ---: | ---: | ---: |
| Disjoint, ascending | 1/10 | 28,188,250 | 289 |
| Disjoint, descending | 2/10 | 27,449,786 | 623 |
| Overlap, ascending | 1/10 | 28,911,627 | 289 |
| Overlap, descending | 1/10 | 29,081,354 | 289 |

The five returns are the four policies for $1517=37\cdot41$ and the
descending disjoint policy for $2257=37\cdot61$. Fourteen previously
returning policies now reach a cap; no previously capped policy gains a
return. The largest successful input in this variant has twelve bits.
The thirty-five caps occur at twenty-nine joins, four private projections,
and two planning stages.

The totals are 113,631,017 contraction steps, 1,490 moment steps, and
26,809 attempted term products. Forty source builds separately account
for 3,879,096 source steps. The counters charge the implementation's
declared arithmetic, row, index, and snapshot proxies. They are not
measurements of physical Python memory or a proof of worst-case dictionary
access cost. These fixed deterministic trials give no general probabilistic
success estimate.

Four additional public branch controls are separate from those forty
trials. For $N=51$ the first three classes are empty and the fourth returns
$3$ by its first moment; for $N=15$ the second class returns $3$. The square
$49$ returns $7$ without acquisition. The input $2^{33}+1$ is rejected by
the input-size preflight without acquisition. All six acquired branch
classes are independently replayed, including their empty boundaries.

## Work disclosure

One preliminary execution ran the local reference, primitive, small-system,
and cap suites. The final execution repeated those controls once and added
the forty public replays and four public branch controls with their six
class replays. Both passed. Across these two audit executions there were
3,494 ordinary contraction calls, fourteen malformed calls, 304 source
builds, seventeen moment readouts, and four public factor-driver calls.
The development ledger separates these calls from the producer's single
declared experiment and records the direct primitive controls separately.

Before declaration or audit execution, source inspection found the missing
`DEFAULT_CAPS` re-export needed by the public driver. The producer added
the import without changing arithmetic, then froze the final source. No
experiment was restarted or selected by its outcomes. The final audit
found no further defect. The separately recorded large raw-incidence
controls are outside this audit and are not claimed as large completed
contractions.
