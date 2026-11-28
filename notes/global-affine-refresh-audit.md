# Independent audit of global affine refresh

`code/check_global_affine_refresh.py` checks refresh as a change of
coordinates in the current parity message, then replays the complete
factor trials using the integrated compiler.

## Pointwise coordinates and pinned fibers

For each supplied factor, the independent reference takes the XOR of
its affine indicators. It then multiplies those factor values. Every
input coordinate is tracked as an affine observable, together with two
additional affine observables.

The finite checks cover 2,732 exhaustive pairs of affine singleton
factors in at most three variables and 640 fixed-seed products in at
most four variables. They compare 25,279 pointwise assignments and
98,848 one- and two-pin fiber counts. For every final free assignment,
the original current-message function has exactly one supported
extension when the refreshed product is one, and none when it is zero.
The transported observables reconstruct that extension. Thus no
factor of two is introduced by a forced pivot.

Named controls include inconsistent singletons, constant-one factors
with a genuine free coordinate, a global affine chart, a zero factor
created by restriction and cancellation, and a three-round singleton
cascade. They also check

$$
                 \sum_{z\in\mathbb F_2}[xz=0]=[x=1]
                 \quad\text{in }\mathbb F_2.
$$

The original relation still admits $(x,z)=(0,0)$. The derived equation
$x=1$ constrains its parity message; it is not a logical consequence of
the original relation. The pin checks apply to coordinates still
represented at the refresh input. They do not restore information about
a bit privately summed earlier.

All checked substitutions preserve unit coefficients and use no term
product or private-summation operation. A consumed pivot is removed
once. Output term counts never increase during refresh. Constant-one
factors are dropped while genuine free coordinates remain live.

## Integrated counts and resource exits

The integrated controls comprise 126 independently verified carry
sources, 96 fixed-seed witnessed systems and two explicit forced/free-bit
regressions. Across both source choices and all three orders, their
224 systems give 1,344 exact parity checks. The carry sources retain
the earlier exhaustive reference of 40,032 Boolean assignments.
The integrated controls perform 203 refresh passes and remove 408
pivots.

In the regression $xz=0$, a private sum produces $[x=1]$. Refresh removes
that forced coordinate, and the final parity remains one. Adding a
genuinely free third coordinate gives zero. This detects both re-summing
an already removed pivot and incorrectly discarding a real free bit.

Every step cutoff from zero through 194 is tested on a 195-step cascade.
Each incomplete refresh raises a resource exit instead of returning a
completed state. Separate controls check retained-list and coefficient
caps, malformed refresh inputs, and twelve integrated compiler cap
exits. A cap never supplies `value_mod2` or an integer `count`.

## Independent replay of all declared policies

The auditor verifies that the only executable change in the public
readout is its compiler import. Inputs, sixty policies, source acquisition,
query budgets, stopping rules and factor verification match the frozen
carry-state baseline.

All sixty adaptive paths and 166 query records replay exactly. There are
127 completed parities and 39 cap exits. Forty distinct query inputs
receive independent integer references, including coefficient checks
of their 2,480 source witnesses and 107,734 equation evaluations on
positive and negative state controls.

The actual records contain 4,822 transported witness certificates,
checked over 183,816 affine-image assignments. Across the query traces,
222 completed refresh passes remove 961 pivots. The auditor checks that
no pivot repeats or also appears among privately summed or genuinely
free coordinates. Each recorded restriction has canonical independent
rows and a nonincreasing term count. On a capped execution, the partial
trace is not treated as a completed parametrization.

| Source | Order | Verified returns / 10 | Queries | Counting steps | Term products |
|---|---|---:|---:|---:|---:|
| Disjoint | Ascending | 5 | 35 | 17,167,244 | 8,030 |
| Disjoint | Descending | 6 | 40 | 16,055,287 | 12,251 |
| Disjoint | States forward | 6 | 40 | 15,956,631 | 11,029 |
| Overlapping | Ascending | 1 | 15 | 29,787,563 | 37,611 |
| Overlapping | Descending | 2 | 21 | 31,952,028 | 48,816 |
| Overlapping | States forward | 1 | 15 | 28,082,486 | 48,044 |

There are 21 verified returns versus sixteen in the matched baseline.
Five previously capped policies now finish, and no previously successful
policy loses its return in this finite comparison. The successful input
set is unchanged: $1517,2257,4757,8509,17947,67591$. Its largest input
still has seventeen bits. This is an improvement across the declared
policies, not a new large-input factorization or a general probability
bound.

All additional queries reached after refresh are charged. The producer
records 139,001,239 counting steps and a separate 8,456,302 source steps
for 166 builds. These are declared counters and bit-work proxies, not
an assertion of total machine bit complexity.

## Audit scope and development ledger

The standalone contract requires canonical unit-weight affine terms,
accurate scopes and live input coordinates. The local tests exercise
transported affine observables; the integrated scalar compiler does not
implement a protected-boundary readout mode.

The final checker performs 1,522 well-formed compiler invocations:
1,344 integrated controls, twelve cap controls and 166 declared-query
replays. The initial sanity pass made 768 calls, and a broader local
pass made 1,344. An initial final-check attempt completed its 1,356
local/cap calls but stopped before its first adaptive query because the
new checker omitted an `isqrt` import. The auditor-only correction and
failed checker source are recorded in
`code/results/global-affine-refresh-audit-development.json`; no producer
source or numerical record changed. Across those reported checker passes
there are 4,990 well-formed compiler invocations. Direct local refresh
tests are separate from that compiler-call count.

The final audit reruns no baseline arithmetic trial. It binds the frozen
baseline result and its completed independent audit. The public producer
has one declared sixty-trial run, with 166 acquired queries. Bounding
the total term work generated by joins remains separate from the exact
refresh operation verified here.
