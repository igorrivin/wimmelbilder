# The fixed signature-index comparison

The exact index is implemented and audited, but this fixed comparison
spends more of its allowance on key construction and maintenance than
it saves in Gaussian searches. The [implementation note](signature-hull-implementation.md)
gives the complete policy and complexity scope.

The [declaration](../code/results/signature-hull-factor-declaration.json)
was written before one full producer execution. It fixes rank threshold
six, the same forty input/source/order policies, and the same class,
trial and source budgets as the [common-hull baseline](common-hull-factor-runs.md).
No factor calls preceded declaration; disclosed primitive affine controls
and independent audits are additional. No producer source changed, and
there was no tuning, restart or omitted declared trial.

The [result](../code/results/signature-hull-factor-runs.json) has SHA256:

    e05843c3a90f9d3d645cda3d6aae52988101a08dc8612ce3664da1ffb4ac9cf4

| Source / private order | Returns / 10 | Contraction steps | Moment steps | Term products |
|---|---:|---:|---:|---:|
| Disjoint / ascending | 1 | 28,794,585 | 184 | 1,372 |
| Disjoint / descending | 2 | 29,806,988 | 356 | 649 |
| Overlapping / ascending | 2 | 28,602,287 | 376 | 1,841 |
| Overlapping / descending | 2 | 28,898,946 | 356 | 638 |

Seven policies return a verified factor, versus nineteen in the baseline.
They are all four at N=1517, both descending policies at N=4757, and
overlapping/ascending at N=17947. There are three distinct successful
inputs; the largest is 15 bits. There is no newly successful policy.
The wider declared inputs remain capped. These deterministic policy
frequencies are not randomized success-probability estimates.

Total counted work is 116,104,078 steps: 116,102,806 contraction and
1,272 moments. The baseline uses 73,677,902. There are 4,500 term products
versus 22,371, but earlier caps prevent treating the smaller product
count as a complete-work saving. Forty source builds retain the same
3,879,096 separate source charges.

The new run performs 9,788 Gaussian fallback tests, with 9,549 union-rank
rejections, versus 131,168 tests and 129,878 rejections previously.
It generates 254,331 signature keys and installs 120,910 incidences.
Key construction alone records 22,760,290 coefficient-bit proxy units;
logical payload storage records 27,531,796. Those repeated costs are
included in the work allowance, along with lookups and removals.

There are 508 recorded nonparallel certificates: 271 signature hits
and 237 fallback merges. Their types are 207 nested halves and
301 intersecting supports. Separate fast paths perform 1,531 parallel
merges and eleven duplicate cancellations. A local certificate is not
a completed factor boundary when its containing contraction caps.

The thirty-three cap exits occur in fourteen bucket joins, five private
eliminations, six global refreshes and eight source-list conversions.
Every cap exposes no boundary, and every completed or capped call leaves
both live index gauges zero. Across calls, the largest live logical
index has 832 incidences and 294,122 payload bits. These are declared
logical proxies, not Python memory or full machine-operation counts.

The [independent audit](signature-hull-audit.md) replays all forty trials,
checks every saved nonparallel certificate, and compares all seven
completed boundaries with integer divisor truth. It separately verifies
canonical signatures, exact pair coverage, single-row insertion,
streaming irreducibility, cross-threshold fallback and cap cleanup.

This experiment establishes a checked implementation and exposes its
current overhead. It does not establish that eager signature indexing
improves complete factor work. The frozen data are retained without
retuning the threshold. The unchanged 2048/4096-bit sparse-source runs
remain acquisition controls, with no large completed factorization added.

The next structural route is [tensor amalgamation](tensor-amalgamation-route.md):
control the acquired representation itself and its normalized support
volume, rather than infer a growth theorem from fewer pair tests.
Numerical comparisons remain working notes, outside the manuscript.
