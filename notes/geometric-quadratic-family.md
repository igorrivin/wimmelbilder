# Geometric affine refresh of the quadratic worklist

This is a fresh, declared comparison on the same sixteen public inputs as
[the early-readout family](early-quadratic-family.md). It changes the
algorithm: after a sufficiently large affine reduction, it retains the
acquired quadratic equations, changes coordinates, and starts a new cubic
worklist. It does not reclassify an old capped run or reset its budget.

The implementation is [geometric_quadratic_family.py](../code/geometric_quadratic_family.py).
The complete declaration, phase records, comparison with the old family,
and bounded controls are in
[the compressed results](../code/results/geometric-quadratic-family-checks.json.gz).
Each phase has a separately hashed compressed certificate in
[the proof directory](../code/results/geometric-quadratic-family-proofs).

## 1. The exact update

Work in the Boolean ring
\[
 B_v=\mathbb F_2[z_0,\ldots,z_{v-1}]/(z_i^2-z_i).
\]
Within a phase, the persistent degree-ordered echelon space is contained in
\(B_{\le3}\). Every newly inserted independent row of degree at most two
is queued once, and its products by all variables are inserted. Old rows
are immutable. This is the same low-row worklist as in
[quadratic saturation](quadratic-saturation-experiment.md), with all low
columns installed initially and cubic columns appended on first use.

Whenever a new nonconstant affine pivot is inserted, the algorithm first
runs the checked first-factor projection and the unchanged sixteen-candidate
readout. A verified factor stops the run. Otherwise let \(v'\) be the
number of free parameters after eliminating **all** current affine rows.
The phase is stopped for a coordinate change exactly when
\[
                 8v'\le7v.                                      \tag{1}
\]
The fraction \(7/8\) is fixed for every input and phase. A constant-one
pivot stops as a contradiction, without an additional readout.

Let \(z=d+K w\) be the resulting affine parametrization. Its free
coordinates are actual old coordinate positions, so its inverse on the
affine solution set simply reads those positions. The original circuit
wire chart is composed with this map; its anchor indices remain original
wire indices. Every retained low row is substituted through the map,
including all quadratic rows, not just affine equations.

A restart may occur while loading the phase's initial equations. Therefore
the restart seed is precisely
\[
 \left\{g(d+Kw):g\text{ is a retained low basis row}\right\}
 \ \cup\
 \left\{g(d+Kw):g\text{ is an unprocessed initial generator}\right\}. \tag{2}
\]
Every processed initial generator already belongs to the retained low
span. The proof records its processed prefix length and the exact index
of each remaining input. Zero images are recorded; the next input list
is the sorted set of nonzero images. No partial transition is installed
if its arithmetic or storage guard fails.

All equations in (2) are sound consequences of the previous system,
and the previous equations are preserved by their low span or their
pending-input entries. Thus the change of coordinates preserves the
actual solution set bijectively. A final candidate is still verified in
the original multiplier circuit and as an integer divisor of \(N\).
Neither its factors nor the diagnostic fixture enter this computation.

On completion, the fixed point has the usual affine-quotient interpretation.
The original-coordinate low space is recovered by lifting the terminal low
rows through the surviving anchors and adding the degree-at-most-two kernel
of the composed affine chart. Affine kernel equations and their products
by one original variable span that kernel. A stable low space also supplies
the degree-three kernel products needed when transporting variable
multiplication. Thus a completed quotient worklist recovers the same least
low closure as working throughout in the original coordinates. The small
controls compare these full spaces; they do not merely compare solutions.
A resource exit makes no such completion claim.

## 2. Proof and cost records

Each successful basis insertion stores its origin (an initial-generator
index, or a previously retained low-row ID and a variable), the bitset of
earlier basis rows used in reduction, its pivot, and a hash of its resulting
row. Hash input is the minimal-width little-endian byte representation.
Cubic-column additions are explicit and append-only. These local
certificates form an acyclic derivation even when expansion into the
original equations would have a much larger degree.

A phase boundary stores its source chart and anchors, every low/pending
source reference and substituted image, the full coordinate map, the next
normalized generators, and a counter delta. The old phase certificates
remain available. Clearing a cubic workspace does not clear its charged
work or discard its proof history.

The inference limits were declared before outcomes:

| Quantity | Limit |
|---|---:|
| Variables in a phase | 128 |
| Active columns in a phase | 100,000 |
| Source insertions across phases | 200,000 |
| Input/product/substitution term visits | 10,000,000 |
| Coefficient, proof and transition XORs | 20,000,000 |
| Selected bit work | \(10^{12}\) |
| Logical matrix plus retained history allowance | \(2\cdot10^9\) bits |
| Safety phase limit | 129 |
| Readout calls / candidates per call | 129 / 16 |

The separate public construction, degree-two prefix, residual substitution
and readout costs remain visible. Their caps equal the previous family's
caps. Transition arithmetic joins the same aggregate inference ledger;
its `transition_*` counters are descriptive subsets, not extra totals to
add again. Readout chart XORs are in the separate readout ledger. Bit-work
counters charge integer widths; they are not elapsed-time measurements.
Logical payload counts exclude Python object/allocator overhead and are
not measured resident memory.

There is one disclosed allocation-order limitation in the recorded source:
the transition constructs its low-column list and source-reference list
just before the first temporary-storage guard. The declared temporary
allowance is
\[
       4v\bigl(1+v+\tbinom v2\bigr)+8192\text{ bits},              \tag{3}
\]
with harmless `max(1,...)` endpoint conventions. It is at most 4,235,776
bits for \(v\le128\). The same guard could be moved before those list
constructions without changing arithmetic or successful counter deltas.
The saved source is left unchanged: we do not claim that this particular
allocation was guarded before construction. Each actual completed
transition's first temporary reservation can be checked from the retained
ledger; its audit is separate from the polynomial soundness certificate.

There are at most \(v_0+1\) readouts: one baseline call and one for each
new independent nonconstant affine consequence, counted across all phases.
Eliminated affine information is retained in the chart, so restarting
cannot create extra copies of the same dimension loss. The geometric
phase dimensions satisfy (1), hence a completed run has
\(O(1+\log v_0)\) phases. This bounds the number of coordinate rebuilds;
it does not make each cubic matrix small. In particular, this experiment
does not establish a polynomial factoring algorithm or a uniform success
rate for quadratic inference.

## 3. Controls and comparison

The five generic controls are an AND equation, three coupled products,
the one- and two-correlation families, and a four-variable system whose
first affine input triggers a restart before its remaining AND equation
has been inserted. For each, the reconstructed original-coordinate low
space equals an independently rebuilt static least closure. Literal
solution sets also agree. The pending-input control has four solutions;
dropping its unprocessed input would incorrectly leave eight.

Ten resource controls include zero phase caps, an aggregate insertion cap
that remains spent after a restart, the phase ceiling, and a rejected
transition reservation. The last retains the old chart and records zero
installed transition payload. A constant-one control confirms that no
readout is added after contradiction.

The arithmetic grid consists of the predeclared smallest/near and
smallest/wide prime pairs at lengths six through nine, each with the
canonical direct tree and the fixed public tree seed zero. Only
\(N\), both bit lengths, and that tree choice enter the public algorithm.
All sixteen construction plans, circuits, degree-two prefixes and initial
charts are checked for exact structural equality with the frozen prior
records. Prime certificates and known factor pairs are used only afterward
to check original equations, every retained chart and low row, and all
transition images.

The declared grid completed with **four baseline factors, eight further
verified factors, and four resource exits**. The old family had four
baseline factors, six further factors, and six resource exits. There are
54 phase certificates and 42 completed coordinate transitions. No actual
arithmetic trial is classified as a completed quadratic fixed point.

| N | Canonical direct tree | Tree seed zero |
|---:|---|---|
| 1517 | Baseline factor | Baseline factor |
| 2257 | Baseline factor | Baseline factor |
| 4757 | Further factor | Further factor |
| 8509 | Further factor | Further factor |
| 17947 | Further factor | Further factor |
| 32881 | Further factor; old run capped | XOR cap |
| 67591 | Further factor; old run capped | Active-column cap |
| 130813 | XOR cap | Logical-payload cap |

The two additional completions are the canonical cases:

- N=32881: phase dimensions
  71,62,54,47,41,35,30,26,22,19,16,14,12,10,8;
  41,392 source insertions, 6,665,717 inference/transition XORs,
  56,653,919,916 selected bit-work units, and 65 checked readouts.
- N=67591: dimensions 99,86,75,65,56;
  22,701 insertions, 323,649 inference/transition XORs,
  12,922,047,619 selected bit-work units, and 46 readouts.

These figures exclude the separately recorded public prefix and readout
work; they are not presented as total running time. The seed-zero N=32881
and canonical N=130813 cases exhaust the same cumulative 20,000,000-XOR
budget, after dimension sequences 73,63 and 98,85,74 respectively. The
seed-zero N=67591 case has no refresh before its 100,000-column cap.
The seed-zero N=130813 case reaches dimensions 99,86 and then the logical
payload cap. All four remain inconclusive.

Every actual transition completes, and its first temporary-storage guard
passes. The largest transition source dimension is 99, so its allowance
in (3) is 1,968,788 logical bits. This observed check does not remove the
before-allocation qualification above. No additional inputs or cap rescue
are part of this stage.

A driver-validation issue is also retained: the first attempt stopped
after the baseline-only \(N=1517\), canonical-tree call because an in-memory
tuple was compared directly with its JSON list representation. The
comparison was corrected to canonical JSON, without changing inference
or caps. That one baseline call was repeated. Thus there are sixteen
retained declared outcomes and seventeen actual public calls; the extra
call's deterministic build, prefix and readout counters are charged
separately. Its unsaved elapsed time is not reconstructed. No worklist or
capped trial was restarted for this repair.

## 4. Reproduction and limits

Run the bounded controls alone with:

```sh
python3 code/geometric_quadratic_family.py --small-only
```

The declared grid is reproducible with:

```sh
python3 code/geometric_quadratic_family.py \
  --output code/results/geometric-quadratic-family-replay.local.json \
  --proof-directory code/results/geometric-quadratic-family-proofs.local
```

A lossless [gzip package](../code/results/geometric-quadratic-family-checks.json.gz)
stores the recorded 68,532,782-byte JSON payload in 7,016,000 bytes. The
[manifest](../code/results/geometric-quadratic-family-manifest.json) binds
both digests and byte counts. The independent auditor accepts either
encoding; packaging performs no numerical run and changes no outcome or
ledger.

A new execution is a new run; the saved driver-repair disclosure describes
the archived experiment, not an instruction to repeat the failed driver
check. The old family's records are retained unchanged. A changed capped
outcome is evidence about these two declared bounded algorithms on these
inputs, not a general dominance theorem under equal caps.
