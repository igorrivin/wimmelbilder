# Negation-augmented sparse readout: implementation and declared controls

The new [producer](../code/negation_orbit_readout.py) implements the exact
finite equation menu in
[negation-orbit-sparse-readout.md](negation-orbit-sparse-readout.md).
It adds simultaneous negation and reflected-cell root values to the frozen
baseline menu. Reflection identifies pairs of half-turn orbits; the
opposite-exclusion lemma makes their apparent lower feedback redundant.
The resulting parameterization needs no dense elimination in the producer.

This stage does not add arbitrary-scale alignments, singleton inversion,
new quotient-tightening rules or the later proposed whole-union equations.
A complete acquisition can retain actual unevaluated inverse queries. The
word “complete” alone does not report a determined factor-prefix parity.

## 1. Implementation and independent checks

The producer imports the frozen baseline validation, logical meter, input
overlay, product-span tests and output handling. Its new grid acquisition
closes every active endpoint under both half-turn and reflection. Lower
grids still refine all upper projections. Two root towers, for $N$ and
$-N$, provide both phases. Both signed towers at a width are committed
atomically; work on an interrupted tower remains charged without turning
it into a completed width.

Each diagonal is assigned its original root constants, with explicit
compatibility checks if the cell is individually self-reflected. A distinct
self-reflected pair uses the two negative-mask root constants. A remaining
two-member reflection orbit gathers both members' output coefficients and
product-zero flags. It emits one independent parameter if neither phase is
excluded; otherwise it emits the forced lower rectangle or zero. The
certificate distinguishes a member excluding both phases from opposite
exclusions on the two members. The latter records the diameter bound that
restricts the rectangle to at most two points.

The [independent checker](../code/check_negation_orbit_readout.py) acquires
grids directly from all original endpoints, gathers coefficients by a
dictionary scan of actual cells, and verifies both root towers and every
completed orbit. For opposite exclusions it checks the at-most-two endpoint
products and the actual refined lower direct/reflected product-zero rows.
It checks all output coordinates separately, including the exact retained
arithmetic expression, rather than only comparing determined answers.

For small controls a separate matrix includes the original baseline rows
and every original simultaneous-negation and reflected-root row. It does
not use the producer's parameterization to define these equations. Exact
elimination supplies independent dimensions, dual witnesses and homogeneous
witnesses. The returned free coordinates must form a basis modulo these
original rows; selected coordinates are explicitly toggled. Literal inverse
values check that the original and retained expressions agree.

Large controls never build that matrix or enumerate inverse values. They
replay the completed sparse certificate and separately evaluate the bound
caller-owned root obligations. A capped result has no final residual
expression or answer; attempted counters can exceed the number of committed
certificate rows. This difference is checked rather than interpreted as
missing completed work.

## 2. Fixed declaration and budgets

The [declaration](../code/results/negation-orbit-readout-declaration.json)
binds the new producer and checker, both reused frozen baseline sources,
the old declaration and result summary, and exactly the two saved pregrid
families. No recompressed family or new origin is included. Every producer
call is executed once. A producer or caller-root resource exit is retained;
a checker, extraction or artifact failure stops the remaining fixed cases
and preserves bounded failure data. There is no outcome-based retry.

The large limits were chosen before execution from the proved fourfold
cell envelope for reflection closure. They differ from the baseline limits:

| Resource | Declared large limit |
|---|---:|
| Cells at one width | 1,048,576 |
| Cells across widths | 80,000,000 |
| Cut candidates | 16,000,000 |
| Rectangle updates | 80,000,000 |
| Classified orbits and emitted free queries, each | 12,000,000 |
| Root candidate trials | 200,000 |
| Certificate bits | 48,000,000,000 |
| Logical payload bits | 64,000,000,000 |
| Selected bit-work units | $4\cdot10^{17}$ |
| Raw artifact bytes per case | 16,000,000,000 |

Word width remains capped at 8192, raw integer width at 16,384 bits,
output count at 4096, input records at 100,000 and input intervals at
500,000. Extraction and caller-root limits are inherited unchanged. The
root trial limit is doubled to cover two signed towers. These are changed
menu controls under a declared geometric budget, not a same-budget timing
comparison.

The payload counts logical producer storage; it is not a measured Python
resident-memory limit. Caller-owned inputs, source loading, independent
replay and caller-root storage are separate. Each case pays its own source
loading and root work. Full results are encoded using the frozen bounded
artifact writer in ordered 32 MiB raw-byte chunks; JSON records can cross
chunks. Serialization, compressed bytes and raw bytes have separate
retained ledgers.

## 3. Small results

The declared small phase passed once in 3.576 seconds. It made 2,273
producer calls: 2,229 regular controls and 44 resource controls. All regular
controls completed; one resource control also completed and 43 returned
resource limits without answers. No failure or rerun occurred.

The regular recipe includes every mask pair and both phases through width
three, the frozen named baseline input recipes, 64 newly fixed-seed mixed
systems, and 35 additional quarter-root, opposite-exclusion and individually
self-reflected-cell controls. The quarter family is checked against its
proved value $[N\equiv7\pmod8]$ in both phases, and the opposite-exclusion
family's three requested parities are checked to vanish.

All 2,230 completed results matched the independently assembled augmented
matrices in dimension, determined output values and every retained output
expression. The checker verified 2,230 free-coordinate bases, 4,728 dual
certificates and ten explicit parameter toggles. The independent matrices
contained 603,144 accumulated original rows, including 133,378 new
negation/root rows. Literal controls evaluated 165,992 inverse values.
Exceptional opposite-exclusion replay checked 24 endpoint products and
21 lower-zero cells. All 43 capped certificate prefixes passed.

No unchanged caller-root controls were rerun in this small phase. The
previously checked frozen helper is bound as source; each large case makes
a fresh separately charged caller-root acquisition and independent replay.

## 4. Large results

The fixed two-case phase completed once, with two complete producer results,
two complete caller-root acquisitions, and no caps, exceptions or retries.
The [final summary](../code/results/negation-orbit-readout-large-summary.json)
binds the full artifacts. These are the same saved public inputs of 2048
and 4096 bits, with their supplied residual moduli extending to widths 3071
and 6143 respectively.

| Saved input bits | Input records | Grid cells across widths | Formal parameters | Retained queried parameters | Whole-query determined mask |
|---|---:|---:|---:|---:|---:|
| 2048 | 4,108 | 11,179,189 | 553,413 | 120 | 4 |
| 4096 | 8,204 | 22,394,825 | 1,109,334 | 119 | 4 |

The output order is `factor_initial`, `factor_left_half`, `quarter_matched`,
`long_skew`. Mask 4 determines only `quarter_matched`: its parity is one
for the 2048-bit input and zero for the 4096-bit input. Both agree with the
previously determined coordinate of the bound baseline. The two requested
factor-prefix coordinates and `long_skew` remain unresolved on both inputs.
No new factor-prefix determination occurred in these two fixed controls.

The baseline retained 149 and 138 queried parameters, respectively; the
new outputs retain 120 and 119. Those counts concern the actual requested
expressions. The total formal parameter counts increase because reflection
refines the grids; comparing those dimensions across different variable
sets would not measure a loss or gain in a fixed matrix's rank. The exact
same-grid span theorem and small matrix checks establish the algebraic
extension separately.

Independent replay checked all 9,214 completed width records and 2,362,836
orbit records. These include 128,779 reflected-root pairs and 122 exceptional
opposite-exclusion cases. The latter were checked through 244 endpoint
products and 168 refined lower-zero cells. The caller-root stages acquired
and independently replayed all 12,314 saved root obligations. No large
literal inverse evaluation or dense matrix was used.

Whole-query values combine four separately retained quantities: the inherited
residual constant, the new residual constant, the original source constant,
and the caller-root value. An output is reported only on the intersection
of the residual stage's determined mask and the caller stage's completed
mask. Merely completing either acquisition is insufficient.

| Saved input bits | Producer seconds | Independent replay seconds | Caller-root/source/replay seconds | Artifact seconds |
|---|---:|---:|---:|---:|
| 2048 | 35.205 | 171.447 | 3.437 | 185.086 |
| 4096 | 88.810 | 940.951 | 4.936 | 321.733 |

The full recorded large-phase interval is 1,756.500 seconds. It includes
the two cases' loading, producer work, independent replay, caller-root work
and artifact generation. It starts after CLI declaration validation and
stops before final-summary serialization; it is not advertised as complete
end-to-end command time. The direct independent verifier reconstructs each
width from the original endpoint family, recording 671,972,608 endpoint
images across the two cases. Its cost is therefore visible separately from
the sparse producer's time. No faster verifier was substituted during the
declared run.

The producer ledgers total 51,734,571,793,777 selected bit-work units.
The separate caller-root ledgers total 715,109,519,476 units, and archive
formatting/encoding reports 7,214,672,838,020 selected units. These are
explicit logical proxies, not measured instruction counts. The maximum
reported producer payload is 9,519,676,350 bits; caller data, independent
replay and physical Python overhead are outside that producer gauge.

The full artifacts contain 1,322,884,325 raw bytes in 41 ordered chunks,
compressed to 115,305,994 bytes. The 2048-bit case uses 13 chunks and the
4096-bit case 28. Both encoding passes and their work are retained; the
raw stream is concatenated before JSON parsing. The final summary is
30,840 bytes. All source bindings, compressed chunk hashes, byte counts and
raw offsets were checked again without rerunning a producer or arithmetic
oracle. These are paired finite observations, not an estimated success
probability or a general factorization rate.

## 5. Binding and reproduction

| Artifact | SHA-256 |
|---|---|
| Producer | `93ca8b755e4f8375e03a3a103ce4c49cd3885bba1151d71cdd88ce441b36d492` |
| Checker | `2a6a369d9ce44caa0eec46617bb34ae72ac86dd74d98b6985a300e1dc28754ca` |
| Declaration | `00589b9c496ca94927abfc5e2f40ecb1c4bf791e045cded49ad0ad2b92e299e5` |
| Small result | `8f9fb4d3f097c13dc8f1f125daff63ca894a80503b83c9d83a8edf0ced1cb295` |
| Large summary | `dedb0cb1b05282ed7bc515da342e9ef510f77e88c0109f9b2f223d7871863eba` |

The executed phases use these commands:

```sh
python3 code/check_negation_orbit_readout.py small --execute
python3 code/check_negation_orbit_readout.py large --execute
```

Reproduction requires a disposable checkout retaining the exact declaration
and source bindings, with this stage's result destinations absent. Optional
declaration and destination paths must lie inside that checkout because
artifact bindings are repository-relative. Existing research records are
never overwritten.

The ordinary sparse theorem and its implementation complete the exact span
test for this enlarged finite menu. They do not assert that the menu
determines every arithmetic inverse query or establishes a polynomial
expected factorization time.
