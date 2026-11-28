# Common-hull normalization in complete factor readouts

The new normalizer retains duplicate and parallel-direction lookups,
then checks neighboring equation-rank buckets for broader affine XOR
partners. Gaussian dependency tags acquire the common equation space.
A partial union rank above the exact threshold rejects the pair early.
Successful nonparallel merges record their input rows, common rows,
extra forms and normalized parent.

The [proof and indexing path](common-hull-compiler-path.md) give the
complete two-term criterion and its cost. The protected-boundary protocol
and direct moment reader remain unchanged.

## Declared comparison

The [declaration](../code/results/common-hull-factor-declaration.json)
was written before the single full producer run. Its forty policies
use the same ten public inputs, two sources and two private orders as
the [protected-boundary baseline](protected-carry-factor-runs.md).
Class, trial and source budgets match exactly. Each class shares three
million counted steps between contraction and moment readout; a trial
has a thirty-million-step cap. Source work is separately recorded.

The algorithm receives only N, source and order. It has no seed or
factor-dependent policy. The declared coalescing order uses duplicate
and parallel lookups first, then ranks r−1, r, r+1 in increasing order
and retained insertion order within a bucket.

The [full result](../code/results/common-hull-factor-runs.json) has SHA256:

    cbf178f1bdb40ff5803605ec916283cf5d4506f9575a0e78a392e3df4c3a5e88

There was one declared producer execution, with no source changes,
tuning or restart. Source hashes, every acquired class and every cap
are retained.

| Source / private order | Returns / 10 | Contraction steps | Moment steps | Term products |
|---|---:|---:|---:|---:|
| Disjoint / ascending | 5 | 17,147,866 | 948 | 6,179 |
| Disjoint / descending | 5 | 18,618,811 | 948 | 5,502 |
| Overlapping / ascending | 5 | 18,773,877 | 948 | 7,863 |
| Overlapping / descending | 4 | 19,133,765 | 739 | 2,827 |

Nineteen policies return verified factors, versus fourteen in the
baseline. Seven overlapping policies newly complete: ascending at
N=2257, and both orders at N=4757, N=17947 and N=67591.
Both disjoint orders at N=8509 now cap. Therefore the successful distinct
input set decreases from six to five; the largest successful input
remains the 17-bit N=67591. The wider declared inputs remain capped.
Neither policy frequency is a general success-probability estimate.

## Where compression saved and spent work

The producer uses 73,674,319 contraction steps and 3,583 moment steps,
for 73,677,902 total, compared with 87,908,991 in the baseline.
It generates 22,371 term products, compared with 150,809.
Both perform forty source builds with 3,879,096 separately recorded
source charges.

The new operation also performs 131,168 pair tests. Of those, 129,878
reach an early union-rank rejection. It installs 1,274 certified
nonparallel merges: 420 nested halves and 854 intersecting supports.
The remaining tests can include an operation interrupted by a cap;
partial work is charged and never interpreted as a completed result.
There are also 3,060 parallel merges and 69 duplicate cancellations.

All nineteen completed boundaries have one affine term on a one-bit
chart. The twenty-one cap exits occur in twenty bucket joins and one
private elimination, with no boundary or moment answer returned.
The smaller final lists and reduced product count do not erase the cost
of unsuccessful pair searches. These counters are selected work proxies,
not wall-clock measurements or complete machine bit-operation counts.

## Independent checks

The [audit](common-hull-compiler-audit.md) uses an independent coefficient
kernel calculation for row-space intersections, rather than the
producer's tagged elimination. It checks all 96,981 ordered affine-support
pairs through dimension four, with 1,529,295 literal point comparisons.
Within that range, eligibility exactly matches an affine or empty XOR.
The ordinary proof establishes the general criterion; finite enumeration
alone would not.

Generic linear tests include intersections containing the constant
vector and 28,328 bounded-intersection calls. Random streaming lists
preserve their full parity function and finish without an eligible pair.
The retained six-point example demonstrates that pair exhaustion does
not give a minimum representation.

The integrated controls check 1,048 complete small boundary contractions
and 572 additional nonparallel certificates. Every declared trial then
replays exactly, and all 1,274 saved arithmetic merge certificates are
independently checked. All nineteen completed boundaries agree with
integer divisor truth at every original factor word. Public branch
controls separately cover empty classes, unequal lengths, squares and
input-size preflight.

The development ledger records an auditor/API synchronization failure
when the new early-rejection certificate preceded the checker's schema
support. It occurred before any integrated or public factor call.
All preliminary and final audit work is additional to the producer run.
No producer defect was found.

The unchanged 2048/4096-bit sparse-source runs remain acquisition
controls; no completed factor boundary at those sizes is added here.
Numerical records remain working notes, outside the manuscript.

## Next acquisition step

A rank-r canonical equation space has exactly 2^r exact signatures:
itself and all hyperplanes, with a complementary equation stored beside
each. A shared signature supplies a certified partner directly.
The new Lean kernel-combination theorem supports their explicit
canonical construction. This index has polynomial cost in the supplied term count and variable
count for logarithmic equation ranks, and is the next implementation target.

Its public preflight and fallback must charge all key construction,
maintenance and higher-rank searches. It has not been substituted into
this frozen run. A bound on arithmetic term growth or complete expected
work per verified factor success remains the global theorem target.
