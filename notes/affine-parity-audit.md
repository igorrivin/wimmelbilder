# Independent audit of affine parity counting and adaptive readout

`code/check_affine_parity_compiler.py` checks the compiler as an
$\mathbb F_2$ evaluator. A completed result supplies `value_mod2`, never
an integer `count`. A resource or unsupported-source exit supplies
neither. The independent arithmetic reference remains outside the
public algorithm.

## Pointwise identities

All 66 nonempty affine supports in dimensions zero through three are
enumerated independently. There are 2,732 ordered two-piece tests on
21,311 assignments and 1,024 fixed-seed overlapping lists on 3,840
assignments. They compare the entire pointwise XOR before and after
coalescence. Additional controls merge two complementary halfspaces
into a resident whole-space term and verify that the resulting equal
supports cancel.

Every terminal list has canonical rows, unit coefficients, distinct
supports and distinct directions. Its ledger satisfies

$$
 R=L+J+2C,
$$

where $R$ is the input-term count, $L$ the retained count, $J$ the number
of parallel unions and $C$ the number of identical-support cancellations.

For all 150 quadratic polynomials in at most three variables, both
source representations and all three cuts are checked pointwise:
900 source calls and 6,588 assignment comparisons. This includes the
overlapping identity

$$
 [uv+\ell=0]=[\ell=0]+[u=1,v=1]\quad\text{in }\mathbb F_2.
$$

The whole-system controls combine those polynomials with 128 fixed-seed
compound systems and five explicit duplicate, contradiction and free-bit
cases. Their 283 systems use 3,577 literal assignments and 3,396 compiler
calls across both representations, both orders and all three cuts.

Fourteen compiler controls check caps and unsupported rank-four sources.
Separate controls check invalid terms, malformed inputs and the standalone
coefficient cap. The retained coefficient uses one bit. The inherited
arithmetic check also charges a raw two-bit value when multiplying by two
before reducing modulo two; this temporary value is not omitted from
the coefficient cap.

## Independent adaptive replay

The fixed declaration contains ten public inputs and four deterministic
policies, giving forty trials. Each public call receives only $N$, source
choice and elimination order. The auditor independently generates the
length classes, follows the recorded parity values, reconstructs every
subsequent pin query and decision, rebuilds every source and replays each
count with its remaining trial budget.

All 51 query results, traces and work dictionaries replay exactly.
Twenty-one distinct public query inputs receive independent exact
integer references. Every completed parity agrees with its reference.
The reference also checks the gate equations and evaluates the gates on
all actual solutions and bounded positive and negative controls.
The fixture factors certify the input promise and never enter a compiler
or source-builder call.

| Source | Trials | Verified factor returns | Queries / source builds | Plans | Counting steps | Term products |
|---|---:|---:|---:|---:|---:|---:|
| Disjoint | 20 | 2 | 31 | 20 | 59,417,733 | 15,974 |
| Overlapping | 20 | 0 | 20 | 20 | 59,580,232 | 57,423 |

The two verified returns use the disjoint source and ascending order:

| Public input | Verified factors | Issued queries | Counting steps |
|---|---|---:|---:|
| 1,517 | $37\cdot41$ | 6 | 1,318,815 |
| 2,257 | $61\cdot37$ | 7 | 4,087,638 |

The remaining disjoint trials stop on their first query step cap.
Nineteen overlapping trials stop on a step cap and one on the retained-list
cap. All recorded statuses and every unsuccessful trial are retained.
These are deterministic fixed-family outcomes; their fractions are not
estimates of a randomized success probability.

The result file separately aggregates the full source-building and
planning dictionaries. The disjoint trials allocate 6,348 source
variables and emit 6,489 equations across their 31 builds; the overlapping
trials allocate 5,160 variables and emit 5,240 equations across twenty
builds. Those totals include repeated acquisition for different queries.
Counting steps alone are therefore not the total construction cost.
The public square-root precheck and final division execute in the
algorithm but have no separate measured bit-work counter; their ordinary
polynomial arithmetic cost must be included in a theoretical bound.

## Further controls and scope

The preceding positive-integer experiment has thirteen distinct completed
queries. Rechecking each with both parity sources gives 26 additional
controls: nineteen complete with the expected residue, while seven
explicitly cap. No value is inferred from a cap.

Fourteen separate readout controls cover unequal factor lengths, the
public square precheck, a prime with no factor, the input-size limit and
zero query or counting-step budgets. Each trace is independently replayed.
These bounded controls generate 22 arithmetic calls and replay the same
22; they are separate from the forty public trials. Six malformed public
inputs are rejected.

The producer has one declared forty-trial run, comprising 51 public
counting calls. The final checker performs 3,531 compiler calls: 3,410
local/cap controls, 26 earlier-integer comparisons, 51 declared-query
replays and 44 calls for the separate readout controls and their replays.
A preceding bounded local development pass performed the same 3,410
local/cap calls. This audit work is not included in the producer table.

The source choice, elimination order, first-cap stop, query limit and
trial-step limit remain fixed throughout the declared experiment. The
audit establishes the implemented parity identities and recorded
adaptive behavior. A polynomial bound on total acquired supports and
joins remains a separate mathematical requirement.
