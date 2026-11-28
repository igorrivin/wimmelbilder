# Lift-orbit readout: declared controls and paired saved queries

This stage tests the exact finite equation menu from
[lift-orbit-linear-readout.md](lift-orbit-linear-readout.md), including its
ability to report unresolved outputs. It does not test the subsequent
negation extension. A completed acquisition returns an exact expression in
remaining actual inverse queries; it need not determine every requested
parity.

The producer is [lift_orbit_readout.py](../code/lift_orbit_readout.py), with
the implementation and resource scope in
[lift-orbit-readout-implementation.md](lift-orbit-readout-implementation.md).
The independent checker is
[check_lift_orbit_readout.py](../code/check_lift_orbit_readout.py).
The [declaration](../code/results/lift-orbit-readout-declaration.json) was
written before either numerical phase. Each phase ran once; the four
large cases used the same frozen sources and declaration. There were no
retries, new origins, factor lookups, or changes selected from the outcomes.

## 1. Independent small controls

The [small record](../code/results/lift-orbit-readout-small.json) passes all
declared checks:

| Interface | Regular calls | Cap controls | Complete | Resource exits |
|---|---:|---:|---:|---:|
| Structural readout | 2,194 | 44 | 2,199 | 39 |
| Caller-root readout | 31 | 11 | 32 | 10 |

The structural controls include every odd-index mask pair at widths one
through three, all odd targets and coherent phases, named mixed-width and
coarse-grid examples, 64 fixed-seed families, empty outputs, and a wide
negative numerator. Every complete result is compared with an independently
assembled binary matrix containing the original equations: both phases,
transpose and half-turn transport, full row and column sums, diagonal
roots, all shifted product-range exclusions, and refined lift relations.
The checker does not construct that matrix from the producer's pair
parameterization.

There are 2,199 exact span, dimension, and expression comparisons and 33
explicit homogeneous toggles. For each selected unresolved coordinate, a
toggle satisfies the original homogeneous matrix and changes that
coordinate. Such a vector is a witness about this equation menu, not a
second arithmetic inverse permutation. Literal inverses independently
check the small arithmetic values and equations: the ledger records
159,211 inverse values and 126,893 original-query checks. Caller-root
controls independently replay 11,502 supplied root terms.

The declared coarse four-cycle at width eight has four formal free
parameters, with one appearing in its requested output. The acquisition
completes and reports that output unresolved. The two additional coarse
multi-output controls have respectively four and thirty free parameters;
all three requested coordinates remain unresolved in each. These controls
prevent successful acquisition from being confused with successful parity
readout.

The complete small phase took 2.406 seconds on this run. This is the
combined checker/control time, not a scaling estimate. Its 44 producer cap
controls comprise five complete results and 39 resource exits; all resource
returns omit final answers and preserve independently checked committed
certificate prefixes. The caller-root cap controls similarly comprise one
complete result and ten exits.

## 2. Fixed paired large inputs and complete-query accounting

The four declared calls are the saved 2048-bit and 4096-bit families,
each before the endpoint grid and after the completed post-grid product
pass and two mask-recompression passes. The final records are extracted
from the bound prior archives; those producers are not rerun. The ordering
is 2048 pre-grid, 2048 recompressed, 4096 pre-grid, 4096 recompressed.

Each family has four separately retained output coordinates:

| Bit value | Saved name | Meaning |
|---:|---|---|
| 1 | `factor_initial` | Original factor-prefix query |
| 2 | `factor_left_half` | Left-half factor-prefix query |
| 4 | `quarter_matched` | Matched-quarter control query |
| 8 | `long_skew` | Skew control query |

The saved field `whole_prefix_determined_mask` means that the corresponding
*whole original query*, including every caller root and constant, is
determined. Its name does not make the two control coordinates factor
queries.

For each case the caller-root source is loaded and bound independently.
Two signed root towers are shared within that case, and every original
root-mask obligation is evaluated with at most four candidate roots. The
source term's `origin` field is a trace identifier, not a coordinate
translation. The four allowed involutive scales give targets $N,-N,N+H$
and $-N+H$ modulo the corresponding power of two. This stage enumerates
neither mask elements nor possible factors.

The complete-query mask is the intersection of the residual determination
mask and caller-root completion mask. On this intersection, the value is
the XOR of the inherited residual constant, the new residual constant,
the original source constant, and the caller-root value. A residual cap
exposes no complete-query answer even if all caller roots complete.

The checker independently replays each large certificate and root stage.
It does not build a dense large structural matrix or evaluate the large
inverse rectangles literally. Prior batch algebra is inherited from the
bound previous audit; extraction newly checks archive bytes, hashes,
stream offsets and final record digests. The paired final check compares
values only where both representations determine the same output. An
empty intersection is explicitly not evidence about unresolved values.

## 3. Four large outcomes

The [large summary](../code/results/lift-orbit-readout-large-summary.json)
records exactly four producer calls and four caller-root calls. All
complete results and resource prefixes passed their independent replay.
No large dense matrix or literal inverse enumeration was invoked.

| Saved input and representation | Input records | Acquired grid cells | Acquisition result | Whole-query result |
|---|---:|---:|---|---|
| 2048-bit, pre-grid | 4,108 | 2,976,257 | Complete | Only `quarter_matched`, parity 1 |
| 2048-bit, recompressed | 8,288 | 19,941,536 | `max_total_cells` | No answer |
| 4096-bit, pre-grid | 8,204 | 5,961,725 | Complete | Only `quarter_matched`, parity 0 |
| 4096-bit, recompressed | 16,475 | 19,941,068 | `max_total_cells` | No answer |

Both complete cases have determination mask 4 and unresolved mask 11.
Thus neither `factor_initial` nor `factor_left_half` is determined; the
`long_skew` control also remains unresolved. The matched-quarter values
are complete original-query parities after adding the separately acquired
caller roots and every inherited constant. They are not factor-prefix
successes or factor readouts.

The pre-grid cases respectively classify 299,779 and 600,717 formal free
parameters. Only 149 and 138 free-query descriptors have nonzero
coefficients in the requested four-output expression. The remaining
actual inverse queries are not evaluated here. A short acquired expression
alone does not bound their evaluation cost.

The recompressed cases cap during grid acquisition after 1,176 and 2,144
committed grid widths. Neither reaches a readout level or product test.
Their certificate prefixes are retained and checked, but they supply no
completed residual expression. This comparison therefore does not decide
whether the finer product cuts would add enough equations after full
acquisition. It shows that their common-axis grid exceeds this declared
cumulative-cell budget. No cap was increased and no second call was made.

All four caller-root stages complete, evaluating 4,109 terms for each
2048-bit representation and 8,205 for each 4096-bit representation:
24,628 term evaluations in total. These stages are charged independently
for the two representations of each input. The paired comparison has
empty determination intersection for both sizes. Its saved `agree=true`
is a vacuous comparison, expressly not evidence of equal unresolved
values.

The independent large replay checks 9,214 complete readout levels,
1,186,253 orbit decisions and 2,372,506 product-range tests, plus two
capped grid prefixes. Across all four cases it reconstructs 12,534
committed grids. This is certificate-level arithmetic verification; the
small matrix tests provide the separate implementation check of the
complete formal-menu span characterization.

| Case | Producer seconds | Independent replay seconds | Caller-root stage seconds | Archive seconds |
|---|---:|---:|---:|---:|
| 2048 pre-grid | 4.941 | 40.693 | 2.207 | 40.771 |
| 2048 recompressed | 0.194 | 3.194 | 2.138 | 5.387 |
| 4096 pre-grid | 16.665 | 325.102 | 3.354 | 86.419 |
| 4096 recompressed | 0.440 | 12.711 | 2.594 | 17.864 |

The full large phase took 580.109 seconds, including source extraction,
digests, independent replay, roots and packaging. Producer calls alone
total 22.239 seconds; quoting that as the total experiment cost would
omit most of the work. The saved ledgers record 14,536,339,848,636 selected
producer bit-work units, 1,430,219,038,952 caller-root units, and
10,649,135,807,598 archival units, separately from the replay and extraction
counters. These are declared logical proxies, not processor instruction
counts or an asymptotic estimate.

The four full artifacts contain 705,053,727 raw bytes in 23 bounded gzip
chunks, totaling 120,272,427 compressed bytes. Their respective raw sizes
are 123,153,483; 81,270,230; 287,310,624; and 213,319,390 bytes. Source
extraction reads and binds 4,086,385,517 raw archive bytes, with another
440,943,360 raw caller-source bytes charged independently. All caps and
outcomes remain in the record.

This is a fixed paired comparison on two supplied inputs. It supplies no
seed-frequency estimate, expected factoring rate, or factorization of
either large input. The baseline menu has an exact implemented readout;
its actual factor-prefix expressions still require additional arithmetic
information. The separately proved negation extension is a future menu
change, not part of these calls.

## 4. Resource and archival policy

The fixed large producer limits include 20,000,000 cumulative grid cells,
262,144 cells at one width, 3,000,000 classified orbits and free-query
records, 20,000,000 rectangle updates, 4,000,000 cut candidates,
$10^{17}$ selected bit-work units, 12,000,000,000 certificate bits and
16,000,000,000 logical payload bits. Logical payload accounting is not a
measurement or bound on Python's physical resident memory.

Caller roots, input extraction and archival have separate declared caps
and ledgers. Each caller-root call allows 100,000 terms, 200,000 root
trials and $10^{13}$ selected bit-work units. Extraction allows at most
8,000,000,000 raw archive bytes and 16,777,216 metadata-line bytes; the
caller-root JSON source has a separate 1,000,000,000-byte bound.

Each case's result and complete or partial certificate are streamed into
32 MiB raw chunks, compressed separately. A JSON record can span chunk
boundaries. The 4,000,000,000-byte per-case archive cap is checked by a
charged streaming preflight before a second streaming emission. Integer
formatting, hashes and both encoding passes have explicit counters; no
single enormous encoded byte string is assembled. The bounded decimal
conversion policy is restored after use.

Producer and caller-root resource returns continue the fixed case list.
A checker, extraction or archival failure stops later cases and retains
a bounded failure capsule with work, bindings and unattempted labels. An
archive cap is never bypassed by an unbounded fallback dump. All declared
attempts and failed work remain part of the comparison.

## 5. Frozen bindings and reproduction

| Artifact | SHA-256 |
|---|---|
| Producer | `47fa9473e8e11a176f4a126e44de9f77bb5325d7493f7f81b415b9f0fa1830b6` |
| Checker | `8e8af01ec4f79a27b327b109d983f3b6d9bb1fe6d62135ab45018c5e65f23767` |
| Declaration | `21e5e6a590667cbd5d3e3f422587131dd938558821f498e227c5eba65659b687` |
| Small result | `70edcf4429750b222e423a669a03be0b0332cae4c897f611c0812900e465fec3` |
| Large summary | `fb763223e0849e8a69fa6086773adb504107fc0591cbface2b3127a39fa48d14` |

The declaration binds all prior source artifacts as well as the current
sources. Exact large chunk and raw-stream hashes are retained in the
large result manifest. Output paths are guarded against overwriting;
reproduction should use a disposable checkout with the declared source
artifacts present and only this stage's generated destinations absent.
The executed commands, once each and in this order, are:

```sh
python3 code/check_lift_orbit_readout.py small --execute
python3 code/check_lift_orbit_readout.py large --execute
```

The small result must be present and match its declaration before the
large command accepts execution. Do not remove or overwrite the frozen
results in the working research checkout.
