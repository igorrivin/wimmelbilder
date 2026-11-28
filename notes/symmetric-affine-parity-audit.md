# Independent audit of the factor-swap query omission

For nonsquare $N$, swapping $(a,b)$ with $(b,a)$ is a fixed-point-free
involution of an unpinned equal-length factor class. Its cardinality is
therefore even. The variant uses this proved zero before constructing
that query; every required pinned parity is still acquired separately.
The argument concerns the complete unpinned scalar sum. It does not make
the source a pointwise zero function or determine any asymmetric pin.

`code/check_symmetric_affine_parity_factor.py` verifies that replacing the
balanced unpinned query by this zero and its explicit decision marker is
the only executable change from the frozen public readout. It compares
the complete Python syntax trees after that single replacement. Both
declarations have the same inputs, policies, count caps, trial caps and
source acquisition rules.

The independent replay reconstructs all forty adaptive paths and their
forty omitted-query certificates. For each certificate, an audit-only
integer reference checks nonsquareness and the fixed-point-free pairing
of the actual class. No public source or compiler call is made for that
omitted query. The replay then verifies all 56 issued queries, including
their complete traces, caps and work dictionaries. Twenty distinct
query inputs have independent integer references; every acquired parity
agrees with its reference. No pinned value is inferred from the omitted
zero.

| Source | Trials | Verified factor returns | Issued queries / source builds | Plans | Counting steps | Term products |
|---|---:|---:|---:|---:|---:|---:|
| Disjoint | 20 | 3 | 34 | 20 | 56,912,997 | 15,637 |
| Overlapping | 20 | 0 | 22 | 20 | 59,812,048 | 54,441 |

All three returns use the disjoint source:

| Input | Order | Verified factors | Queries | Counting steps |
|---|---|---|---:|---:|
| 1,517 | Ascending | $37\cdot41$ | 5 | 571,582 |
| 1,517 | Descending | $37\cdot41$ | 5 | 953,432 |
| 2,257 | Ascending | $61\cdot37$ | 6 | 2,089,587 |

The additional completion is a second policy on the already successful
input 1,517. No larger input completes. Seventeen disjoint trials stop
on a query step cap. Nineteen overlapping trials stop on a step cap and
one on a retained-list cap. These fixed deterministic outcomes do not
estimate a randomized success probability.

The omission does not imply fewer issued queries in the entire capped
experiment. The old policy stopped before some later queries were
reached. The variant reaches more of them: 56 issued queries versus 51
in the baseline. For a complete path the proved unpinned query saves one
call; capped paths can change their stopping point. All newly reached
queries and their source construction are charged.

The result includes separate aggregate planning and source-building
dictionaries. The disjoint trials allocate 6,711 variables and emit
6,890 equations across 34 source builds; the overlapping trials allocate
5,376 variables and emit 5,486 equations across 22 builds. Counting steps
are the declared counters, not total machine bit work. Public square-root
and division work also remains part of the mathematical cost, as in the
baseline.

Fourteen bounded API controls independently replay unequal-length
readout, the square precheck, a prime with no factor, the input limit and
zero query/step budgets. They generate fourteen arithmetic calls and
replay fourteen; six malformed inputs are rejected. The final checker
therefore performs 84 compiler calls: 56 declared-query replays and 28
calls for those separate controls. It reruns no baseline arithmetic
trial and does not alter any baseline artifact.

The public ledger across the two separately declared readout versions is
eighty trials and 107 acquired parity queries. The completed implementation
uses a proved symmetry before acquisition; the total-support and
contraction bounds needed for a general polynomial algorithm remain open.
