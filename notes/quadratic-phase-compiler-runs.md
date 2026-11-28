# First exact phase-compiler runs on complete multiplication circuits

The [compiler](../code/quadratic_phase_compiler.py) implements the two
one-variable elimination cases in
[the proved plan](quadratic-phase-compiler-plan.md).
It uses the original quadratic equations of the existing direct-adder
presentation, including all product, length and oddness conditions.
Query pins are inserted before any elimination. It receives no factors.

The [driver](../code/run_quadratic_phase_compiler.py), separately saved
[declaration](../code/results/quadratic-phase-compiler-declaration.json)
and [results](../code/results/quadratic-phase-compiler-runs.json) bind the
public inputs, fixed orders, caps and source hashes. The declaration was
written before executing the arithmetic suite. No cap was raised after
observing an outcome.

## What is computed

First solve all affine equations and substitute their uniquely
determined pivots into the quadratic equations. Repeat if any becomes
affine. A removed pivot has one extension, so it creates no factor two.
Remaining variables absent from all factors still contribute a factor
two when summed.

Each remaining quadratic indicator starts as two half-weight phases.
The compiler uses exact rational coefficients, canonical affine
supports, and quadratic substitution in Boolean squarefree monomials.
A bucket consumes all active factors containing the selected variable.
It processes every pair of terms at each join, then eliminates the
variable and merges matching normalized terms. A final nonnegative
integer is checked before its parity is returned.

The implementation expands affine substitutions explicitly; it does
not claim to use the plan's faster dense matrix backend. Its counters
record the actual monomial products, row operations and coefficient
operand-size proxies. They are not complete machine bit-operation counts.
The coefficient cap is checked after a rational operation, not before
allocating its intermediate result. The structural precision bound
applies to the complete Boolean counting source; the generic term
interface is not a strict allocator for arbitrary huge inputs.

## Fixed arithmetic suite

For each public length class, the main suite includes all assignments
of at most two interior first-factor bits. Each is run in increasing
and decreasing original variable order.

| \(N\) | Lengths | Runs across both orders | Unpinned count | Outcome |
|---:|---|---:|---:|---|
| 35 | (3,3) | 6 | 2 | All complete |
| 65 | (3,4) | 6 | 1 | All complete |
| 77 | (3,4) | 6 | 1 | All complete |
| 143 | (4,4) | 18 | 2 | All complete |
| 31 | (2,3) | 2 | 0 | Both complete; prime/empty control |
| 49 | (3,3) | 6 | 1 | All complete; square control |

The 44 completed runs give eight checked factor readouts for distinct
semiprimes and two for the square control. The readout uses the acquired
count table, not a supplied factor: a singleton gives its bits from
unary moments; a two-point support is isolated by one bit and read by
the mixed row. The resulting divisor is checked against the original \(N\).
The two empty prime controls return no factor.

The [independent audit](quadratic-phase-compiler-audit.md) replays all
46 saved runs with exact source, trace and work equality. It separately
checks 1,932 raw phase terms, 1,936 products, fixed cross-term controls,
304 small quadratic-system runs, and cap/malformed-input behavior.
Its arithmetic reference uses integer operand multiplication and
independent deterministic gate assignments, including every original
equation. The compiler's literal validation is not a source of its counts.

Most of these small counts are settled entirely by affine preprocessing.
Only the two unpinned \(N=143\) runs retain nonlinear equations: three
free variables and two quadratic rows. Each processes four phase
products with a largest list of four terms. Thus these small successes
do not establish broad arithmetic effectiveness of the phase joins.
The independent term-operation audit checks those joins and eliminations
on a much larger literal algebra grid.

## Predetermined stress input, with both outcomes retained

The additional unpinned class is \(N=2491\), lengths \((6,6)\).
Its source has 108 variables and 112 equations. Both orders have the
same affine preprocessing result: rank 74, 34 free variables and
36 remaining quadratic equations.

| Order | Exit | Current variable/stage | Processed term products | Largest retained list | Largest coefficient size |
|---|---|---|---:|---:|---:|
| Increasing | work cap | 2, bucket join | 3,579 | 1,024 | 12 bits |
| Decreasing | work cap | 79, private elimination | 1,868 | 852 | 9 bits |

Neither run returns a count or parity. They are not completed failures
of a factoring algorithm and give no general probabilistic conclusion.
They identify actual representation and normalization work to improve.

The fixed limits were 512 variables, 4,096 equations, 20,000 term
products, 2,048 terms per list, 3,000,000 charged steps and 16,384
coefficient bits. The step limit is checked after an aggregate charge;
the saved totals are 3,000,475 and 3,000,001. A new list key is checked
before insertion. The per-list limit is not a bound on total physical
memory across all input, output, active and scratch objects.

Across all 46 runs the record contains 5,455 term products and
6,268,960 charged steps. No 2048/4096-bit complete multiplier was run
with this compiler. The earlier large column counts have their
separate scope and do not validate this full-network acquisition cost.

## Next comparison selected by this evidence

Every individual AND or majority source equation has quadratic polar
rank at most two. Affine substitution preserves that property. Such
a quadratic admits a verified two-piece affine source representation,
described in [rank-two-affine-source](rank-two-affine-source.md).
It starts with the same two terms but avoids signed halves and
quadratic phase normalization. Projected overlaps retain integer
multiplicities.

The next comparison should preserve this suite and its caps, and charge
the source conversion as well. It may reduce normalization work or
retain more terms because the present signed phases can cancel.
No superiority or polynomial-growth theorem is inferred in advance.

Reproduction:

    python3 code/run_quadratic_phase_compiler.py --output code/results/quadratic-phase-compiler-runs.local.json
