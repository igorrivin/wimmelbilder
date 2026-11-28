# Independent audit of parallel-coset coalescence

The checker is `code/check_parallel_coset_compiler.py`. Its independent
references enumerate affine truth sets, reduce their defining equations
by dense-column Gaussian elimination, evaluate Boolean equations
literally, and count factor pairs by bounded integer division. The
reference counts are never passed to a compiler.

## Local identities and streaming policy

The finite controls cover all 66 nonempty affine supports in dimensions
zero through three. They check 261 equal-weight parallel parents at
weights 1, 2 and 7, using 1,962 assignment comparisons. Every parent has
rank one less than its children and exactly their disjoint union as its
support.

The checker also evaluates 8,196 weighted two-piece lists on 63,933
assignments and 512 fixed-seed lists with overlapping supports on 1,920
assignments. It compares the entire integer-valued function before and
after coalescence. Each returned list has canonical rows, distinct
supports and distinct pairs of direction and weight. The charged merge
counts obey

$$
 M=R+J_{\mathrm{identical}}+J_{\mathrm{parallel}},
$$

where $M$ is the number of input terms and $R$ the number retained.

The policy depends on the incoming order. Six point indicators at
$\{0,1,2,3,4,5\}\subset\mathbb F_2^3$ give two terminal pieces in the
order $0,1,2,3,4,5$, but three in the order $0,4,1,3,2,5$. Both represent
the same function. The checker does not interpret a terminal list as a
minimum-size representation.

Two parallel points merge under a one-key cap. The four points of
$\mathbb F_2^2$ encounter a second retained key before reaching their
one-piece final representation: their stream exits under a one-key cap
and completes under a two-key cap. This distinguishes the actual
streaming resource requirement from the eventual output size.

Thirteen controls check these cases and the variable, equation, step,
product, list and coefficient caps. Four invalid weighted terms and
seven invalid parent pairs are rejected. A polar-rank-four source is
rejected without supplying a count. The public coalescer assumes
canonical input supports; these checks do not change that precondition.

For whole Boolean systems, 150 exhaustive single quadratic equations
in at most three variables and 128 fixed-seed compound systems give
278 controls. Each is counted with both elimination orders and all
three source cuts: 1,668 calls, checked against 3,548 literal assignments
computed once per system. These are bounded identity checks.

## Declared multiplication family

The fixed family contains ten public inputs with equal factor lengths
6, 7, 8, 9, 12 and 16. Each input has three declared pin patterns, two
orders and two compilers, giving 120 rows. The independent replay checks
the complete result, trace and work dictionaries, as well as every
source digest, all 30 source builds and ten plans.

For every source and pin pattern, direct integer enumeration supplies
an independent exact factor-pair count. The checker also verifies every
gate equation and evaluates the deterministic gates on all actual
solutions and bounded positive and negative controls. This reference
enumeration is an audit of the finite inputs, not a proposed polynomial
factor algorithm.

| Compiler | Completed rows | Resource exits | Term products | Charged steps | Peak retained terms |
|---|---:|---:|---:|---:|---:|
| Identical-support merging | 11 | 49 | 51,565 | 154,940,962 | 646 |
| Parallel-coset merging | 13 | 47 | 36,879 | 151,353,692 | 496 |

There are 5,278 parallel merges in the second row. Its two additional
completed queries belong to the declared seven-bit factor-length class.
Neither compiler completes a declared query at factor lengths 8, 9, 12
or 16 under these caps. These outcomes do not estimate a general success
probability or establish an asymptotic bound.

## Accounting and descriptor controls

The first producer attempt made 108 arithmetic calls before its
sixteen-bit presentation plan exceeded the default planning cap.
The old driver, declaration and all 108 progress summaries are preserved
in `code/results/parallel-coset-initial-attempt.json`. The final declaration
raises only the planning cap from 100,000 to 200,000. Its arithmetic
inputs, counting caps and compiler implementations are unchanged.

The checker verifies the exact source change, binds both declarations,
matches every initial summary to its final counterpart and reconstructs
the rejected planning call. The producer ledger therefore contains 228
arithmetic calls, including the first attempt's additional 270,274,386
charged steps and 86,632 products. It records 27 initial source builds
and ten attempted plans separately from the final 30 builds and ten plans.

The two original descriptor controls use 2,048 and 4,096 Boolean
coordinates. Both reach the three-million-step cap. They are retained
as resource exits, without a completed output identity. Their dimensions
are not semiprime input bit lengths.

Two additional descriptor-only calls use the separately declared linear
step cap $4096V$. Both complete the same identity: sixteen disjoint
rank-24 cosets of weight three become one rank-20 support of weight three,
using fifteen parallel merges. Their charged step totals are 3,677,245
and 7,363,645. The source rows have explicit independent pivots, and their
sixteen right-hand-side vectors form a complete four-dimensional affine
coset. The independent reference checks that finite right-hand-side
identity and the output equations, without enumerating either enormous
Boolean cube. The final audit reproduces both earlier cap exits and both
later completed records, including their work dictionaries. There are
four public descriptor calls in total and no additional arithmetic calls
in this separate experiment.

The checker had two bounded local development passes, then an initial
full replay whose 120 arithmetic rows passed before an overly strict
descriptor-completion expectation raised a resource exception. The
failed checker source and work ledger are preserved in
`code/results/parallel-coset-audit-development.json`. The corrected final
audit treats resource exits as recorded outcomes. Audit work is separate
from the producer's arithmetic ledger. Across the reported checker
passes there are 6,693 bounded local compiler calls, 240 arithmetic
replays and five descriptor replays; the saved final pass contains
1,675, 120 and four respectively. No additional public counting outcome
is inferred from these repeated checks.

All step totals are the implementation's declared counters and bit-work
proxies. They are not elapsed times or a complete machine bit-cost model.
