# A fresh family with appended cubic columns and early readout

The [implementation](../code/early_quadratic_family.py) runs a fresh public
pipeline on sixteen predeclared multiplier presentations. It constructs
the direct circuit from the integer, factor lengths and tree seed, runs
the bounded degree-two prefix, and then retains quadratic consequences
using the worklist from the [saturation experiment](quadratic-saturation-experiment.md).
There is no previously acquired case-pool chart in this pipeline.

Four trials find factors in the baseline projected readout. Six more find
factors after the new worklist derives affine consequences. The remaining
six stop inconclusively at their predeclared caps. Every trial and cap is
retained. This is a fixed small family, not an estimate of an asymptotic
success probability.

## 1. The declared family and public interface

The public call is

    public_trial(N, alpha, beta, tree_seed)

The exact input classes, each with tree seeds `None` and `0`, are:

| Integer | Factor lengths |
|---:|---:|
| 1517 | 6, 6 |
| 2257 | 6, 6 |
| 4757 | 7, 7 |
| 8509 | 7, 7 |
| 17947 | 8, 8 |
| 32881 | 8, 8 |
| 67591 | 9, 9 |
| 130813 | 9, 9 |

The [fixture](../code/fixtures/quadratic-family-inputs.json) was fixed before
inference. Its recipe pairs the smallest prime of each length with the
next or the largest prime of that length. Its factors and prime
certificates are used only after a public trial returns. They are not
arguments to construction, preprocessing, the worklist or its callback.
The fixture digest is saved with the results. These paired shapes are
useful controls; they do not represent randomly sampled semiprimes.

The direct compression plan depends on the public lengths and the fixed
tree seed. The two presentations are not two independent arithmetic input
samples. Each circuit and its builder work, exact prefix equations,
retained chart and prefix operation records are saved.

## 2. Appending columns is an exact representation

For \(v\) current variables, install every monomial of degree at most two
first, in degree-then-numeric-mask order. A cubic monomial receives a new
column when it is first encountered while constructing a source product.
Columns are never renumbered, and all cubic columns remain above every
quadratic or affine column. Old basis rows are immutable.

The finite dictionary is an embedding into the full Boolean degree-three
space. A missing monomial has coefficient zero in every currently stored
row; it is not dropped from a newly generated source. If a product needs
it, the implementation either appends its column before encoding the term
or reports an explicit active-column/storage cap. Every new monomial and
its column index are recorded in an append log.

Consequently a completed, uncapped worklist computes exactly the same
least fixed point
\[
             L(R)=\left(R+\sum_i x_iR\right)\cap F_2
\]
as a complete static-universe calculation. Changing the order of cubic
columns can change pivot choices, intermediate rows, work and the location
of a capped exit. No equality of capped trajectories or success
probabilities is asserted.

All old low-pivot and queue rules are preserved: each new row of degree at
most two is queued once; each queued row is multiplied by every variable;
old pivots are never backward-reduced or replaced. Cubic rows support
elimination but are not themselves multiplied. The worklist is not the
strongest possible rule that permits arbitrary eligible cubic products.

## 3. Early readout and its exact stopping rule

After the public degree-two prefix, the baseline projected readout is
attempted once with a cap of 16 candidates. If it verifies a proper divisor,
the trial stops as `factor_found`, with reason `baseline_readout`. This
can happen even when the prefix itself has stalled. If a capped prefix has
no baseline factor, the trial remains inconclusive; it does not borrow a
fresh worklist allowance to continue that prefix calculation.

During a worklist run, a new nonconstant affine pivot triggers another
projected readout. Its exact basis IDs, affine rows, resulting original
chart and work are saved. The new row has already been installed with a
complete proof before the callback runs. Every original solution remains
in the chart. A projected dimension above four is only an inconclusive
readout: its candidate cap does not terminate the worklist. When the image
fits, the frozen readout enumerates at most 16 first-factor candidates,
checks division and reconstructs and verifies the original circuit.

A verified factor stops the trial immediately. This may leave the current
queue item only partly processed. The recorded event identifies the last
completed source insertion and the queue position; it does not assert
queue exhaustion. A constant-one pivot proves inconsistency and terminates
without a readout. Thus, with \(v\) source coordinates, there are at most
\(v+1\) calls: the baseline plus at most \(v\) independent nonconstant
affine consequences.

Early readout changes how much inference is needed before a checked factor
is returned. It does not claim that the entire retained affine chart has
become the exact solution set. In fact, all new successful trials stop as
soon as the first-factor projection reaches dimension four, which allows
the fixed 16-candidate verification.

## 4. Budgets fixed before the first trial

The direct planner admits total factor length 18, 100,000 plan steps and
4,096 sampling words. Explicitly allowing length 18 is necessary for the
declared \(9\times9\) classes; it was fixed before execution, not added
after a default length-17 rejection.

The fresh degree-two prefix uses these declared limits: 18 input bits,
300 variables, 2,000 equations, 300 rounds, 10,000 matrix columns, 20,000
generated rows, 100 million logical matrix bits, two million polynomial
term operations, two million bitset XORs, \(10^9\) XOR operand bits,
100,000 polynomial terms, and the existing two-candidate completion check.
All helper cap fields are saved. The actual direct circuit sizes are
108, 147, 192 and 243 variables across the four length classes.

The new worklist caps are:

| Quantity | Cap |
|---|---:|
| Source coordinates | 128 |
| Actually allocated columns | 100,000 |
| Source insertions | 200,000 |
| Input/product term visits combined | 10,000,000 |
| Coefficient/proof XORs combined | 20,000,000 |
| Selected coefficient, proof and construction bit work | \(10^{12}\) |
| Actual-growth logical payload | \(2\cdot10^9\) bits |

Storage is checked before source, column, row, proof and history growth.
The ledger counts source terms, actual column labels and indices,
coefficient-row payloads, hexadecimal proof masks, queue and low-row
outputs, attempt metadata, pending rows and a bound on checkpoint history.
It does not allocate or charge a full \((\dim F_3)^2\) matrix in advance.
It also does not claim that an arbitrarily growing active matrix is cheap:
four actual trials hit the logical-payload cap.

Readouts have a separate, explicitly charged allowance: at most 129 calls,
16 candidates per call, two million chart/projection XORs and \(10^{10}\)
selected bits in aggregate. A conservative bound for the frozen library
readout is reserved before each call; chart XORs and the library's complete
work records are also retained. A readout-budget failure is inconclusive.
No such callback-budget failure occurs in this family.

These ledgers are explicit algorithmic payloads and operation charges, not
wall-clock or physical-RSS measurements. Indexing, serialization and
interpreter overhead have their own representation costs. Public planning,
building, prefix processing, residual rebuilding, worklist inference and
readout are separate saved stages; none is treated as a free source oracle.

## 5. Proof format and interruption points

The acyclic certificate format is the same local derivation mechanism as
the saturation experiment. A successful row originates from an initial
generator or a variable times an earlier low row, followed by XORs of
earlier basis rows. Its certificate saves those earlier IDs as a bitset.
The append log fixes the monomial interpretation of every column.

Row hashes now use the nonzero integer's **minimal-width little-endian
encoding**. Appending higher zero columns therefore does not change an old
row hash. Every successful insertion records the active column count at
that time. Failed zero insertions retain outcome/work records; a
cap-interrupted attempt retains its origin and partial-work state.

Each worklist trial has its own streamed gzip proof file under
[the proof directory](../code/results/early-quadratic-family-proofs).
Its filename, digest and byte count are bound from the
[main result file](../code/results/early-quadratic-family-checks.json).
The four baseline-only trials need no worklist proof file. High cubic rows
are reconstructed from their certificates rather than serialized twice.
All low rows are saved explicitly.

Early factor exit is different from completed saturation. None of the
twelve actual worklist runs exhausts its queue: six return a verified early
factor, while six hit a declared cap. The four independent small complete
controls, rather than these interrupted actual trajectories, check equality
with repeated static-universe \(L\) computation.

## 6. Every declared outcome

Here `LIFO` means the canonical tree and `0` means the fixed seed-0 tree.
Projected dimensions are measured before and at the last readout.

| \(N\) | Tree | Source variables | Readout calls | Projection | Outcome |
|---:|---|---:|---:|---:|---|
| 1517 | LIFO | 26 | 1 | \(4\to4\) | baseline factor |
| 1517 | 0 | 29 | 1 | \(4\to4\) | baseline factor |
| 2257 | LIFO | 27 | 1 | \(4\to4\) | baseline factor |
| 2257 | 0 | 29 | 1 | \(4\to4\) | baseline factor |
| 4757 | LIFO | 46 | 5 | \(5\to4\) | new early factor |
| 4757 | 0 | 47 | 5 | \(5\to4\) | new early factor |
| 8509 | LIFO | 48 | 42 | \(5\to4\) | new early factor |
| 8509 | 0 | 48 | 34 | \(5\to4\) | new early factor |
| 17947 | LIFO | 71 | 16 | \(6\to4\) | new early factor |
| 17947 | 0 | 73 | 23 | \(6\to4\) | new early factor |
| 32881 | LIFO | 71 | 31 | \(6\to6\) | XOR cap |
| 32881 | 0 | 73 | 16 | \(6\to6\) | logical-payload cap |
| 67591 | LIFO | 99 | 32 | \(7\to5\) | logical-payload cap |
| 67591 | 0 | 100 | 6 | \(7\to7\) | active-column cap |
| 130813 | LIFO | 98 | 18 | \(7\to7\) | logical-payload cap |
| 130813 | 0 | 99 | 15 | \(7\to7\) | logical-payload cap |

The newly checked factors are \(67,71\), \(67,127\), and \(131,137\), in
both orientations. The baseline factors are \(37,41\) and \(37,61\).
Successful candidate pairs are verified against the original circuit.
After-result fixture checks verify retained rows and charts; they do not
choose a source, split, pivot, budget or stopping point.

The new worklist costs are retained for every trial:

| \(N\), tree | Insertions | Active columns | Combined XORs | Selected bit work |
|---|---:|---:|---:|---:|
| 4757, LIFO | 975 | 3,334 | 7,476 | 21,238,745 |
| 4757, 0 | 854 | 3,289 | 6,760 | 21,455,226 |
| 8509, LIFO | 23,710 | 17,300 | 1,947,711 | 15,392,583,617 |
| 8509, 0 | 23,029 | 17,349 | 1,501,452 | 13,443,217,686 |
| 17947, LIFO | 10,233 | 30,177 | 112,394 | 2,080,757,538 |
| 17947, 0 | 11,689 | 44,383 | 133,231 | 4,025,747,190 |
| 32881, LIFO | 65,071 | 54,456 | 20,000,000 | 500,864,020,241 |
| 32881, 0 | 60,668 | 59,337 | 5,864,279 | 157,580,773,502 |
| 67591, LIFO | 39,829 | 90,508 | 667,311 | 30,097,124,034 |
| 67591, 0 | 9,869 | 100,000 | 188,966 | 15,075,312,000 |
| 130813, LIFO | 41,984 | 81,430 | 519,514 | 22,449,906,262 |
| 130813, 0 | 37,472 | 93,839 | 334,344 | 21,286,622,452 |

The six caps are genuine inconclusive outcomes. In particular, the
\(67591\) canonical chart improves from projected rank seven to five,
but 32 projected candidates still exceed the unchanged 16-candidate cap.
No run is rescued by increasing that threshold or by enlarging a worklist
cap. No trial is restarted after observing its outcome.

## 7. Checks and interpretation

Before the family run, four fixed tiny systems compare appended-column
completion with an independent repeated static-universe calculation.
Seven cap controls and a constant-one/no-callback control also pass. Source,
helper, fixture and proof hashes and the Python version are recorded.
The main result file is 10,324,278 bytes; the twelve compressed worklist
proofs total 34,151,524 bytes.

Run the fixed suite with:

    python3 code/early_quadratic_family.py \
      --output code/results/early-quadratic-family-checks.json \
      --proof-directory code/results/early-quadratic-family-proofs

On an uncapped completed computation, appended columns preserve the exact
least \(L\)-fixed point. A successful early readout is justified by already
proved affine consequences and direct arithmetic verification. With finite
caps, the extra checkpoints have charged costs and the changed cubic order
can alter where resources are spent; no general capped-performance
domination theorem is claimed.

The family establishes a concrete fresh-pipeline gain beyond its baseline
readout on six predeclared presentations, while retaining six larger capped
outcomes. It does not prove a uniform acquisition rate, degree completeness,
or polynomial-time factorization on arbitrary inputs.
