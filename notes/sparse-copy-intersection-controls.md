# Sparse copy-intersection controls

The frozen protocol completed once: **189 small calls and 12 wide calls**,
with every prescribed outcome passing. The small phase returned 160
complete intersections, 18 expected resource exits, eight invalid inputs
and three constructor rejections. All twelve wide intersections completed
and matched an independently reconstructed full overlap graph. There
were no retries, changed caps, failures or unattempted cases.

This validates the declared pair-copy intersection implementation and
its retained certificates. It does not acquire a joint dependency kernel,
evaluate a factor-prefix query, demonstrate target gain, or establish an
expected whole-path complexity law.

## Frozen protocol and bindings

The [implementation contract](sparse-copy-intersection-implementation.md)
specifies the API, sparse boundary test, component state and costs. The
[controls plan](sparse-copy-intersection-controls-plan.md) fixes every
request, cap, reference operation and failure rule. Static review before
declaration included the actual-width endpoint charge, prepared-seal
retention across a commit cap, and the width-parameter diagnostic guard.
Only syntax compilation preceded the metadata gate; the core and
arithmetic references were not used to choose fixtures or thresholds.

| Item | SHA-256 |
|---|---|
| [Core](../code/sparse_copy_intersection.py) | `47b1a891bc59e43743334a14efd7b3dd4db27ad4d37e2d7863347752f144e5ec` |
| [Checker](../code/check_sparse_copy_intersection.py) | `cdd2363a30b5de1e1bbc8c6fade00ca45f46170210537de8b6b3ed79837b340b` |
| Implementation contract | `8fb820a7cdf044f59b9c5db2758537fd1f6f33ce39483690b37b288d9d5d618b` |
| Control plan | `61ffafbe40b350dad882622b3b7541a64404b050fbe1b3e52440b047eabfa018` |
| [Preparation](../code/results/sparse-copy-intersection-preparation.json) | `cd81d344d43076d3c9f79d16999950eeab6b6d8f0c4b8da5224f6eda5a3271be` |
| [Declaration](../code/results/sparse-copy-intersection-declaration.json) | `bc01bc11c837e9074b583247169ff09c36ba05a7c43721bc7747610986d02dca` |
| [Small summary](../code/results/sparse-copy-intersection-small.json) | `28886ae60ca69035547bcc3b3d96a28473d4e0a8e1dcddf908ff60d54d283b9c` |
| [Wide summary](../code/results/sparse-copy-intersection-large.json) | `6cf70004b7b944ec717b9c65f4f8d7556fe99daac59a9c812db1f076724f5be1` |
| [Closing ledgers](../code/results/sparse-copy-intersection-closing-ledgers.json) | `3cdd13b623360525f4fb8ba22b6d97ed0448b461a3e556dd08a54cc936bfb192` |

The declaration also binds three unchanged packaging/import dependencies,
including the frozen Newton inverse helper, all expanded cap dictionaries
and the exact call lists. Preparation passed six metadata checks and made
zero producer/helper/reference calls. The wide phase bound the successful
small summary and its compressed archive before entering any wide call.

## Small outcomes and cap prefixes

The 148 exhaustive cases cover all 2, 5 and 34 ordered disjoint interval
families on odd-index domains of sizes 1, 2 and 4, respectively, with
every relative odd scale. Empty families, full domains, adjacent distinct
atoms and gaps are included. Twelve further fixed cases at widths 4, 5
and 6 exercise common physical scales, negative/noncanonical inputs,
alternating singleton atoms, halfturns and reflection.

The independent oracle literally counted every small atom-pair overlap
and also checked its separate floor-reciprocity count. Dense graph
traversal supplied the entire intersection basis. Replay checked the
producer's minimum-active choice, actual signed boundary coefficient,
completed membership probes and physical witness, union-by-size state,
and every seal against that full graph. It did not use the producer's
seal flag as its reference proof of closure.

All fifteen zero-cap requests stopped at their named guards. The three
later requests preserved the prescribed states:

| Request | Committed events | Sealed outputs | Pending comparison |
|---|---:|---:|---|
| `max_comparisons=1` | 1 | 0 | No; next group selected |
| `max_output_components=1` | 3 | 1 | Yes; next seal decision retained |
| `max_total_terms=4` | 1 | 0 | Yes; next boundary not entered |

The zero output-component cap retained two merges and the next pending
seal decision. The zero membership cap retained its completed boundary
prefix. Every resource result omitted the complete dimension fields.
These controls check the declared interruption points; they do not claim
to execute every possible late commit or filesystem failure. The replay
also supports a prepared component retained across a commit cap, but no
extra case was added after outcomes to force that path.

Across the small phase, the recorded core selected 920 atom visits,
committed 653 events, sealed 450 vertex incidences and forced 198 vertex
incidences. These are sums over different invocations, including capped
prefixes, not one graph's cardinalities. All invalid-data and constructor
causes matched the fixed recipe.

## Complete wide graph results

The widths below are modular-domain widths. No input $N$, factorization
promise, finite field or wide point enumeration is involved. Every wide
atom-pair count was acquired by the independent floor-reciprocity oracle,
then the entire dense graph was reconstructed. The twelve cases used
3,976 atom-pair counts in total. The sparse producer itself made no
interval-count call.

Here $r$ is the supplied atom count, $d$ the complete intersection
dimension, and visits the producer's actual selected-atom counter.
Times are the separately recorded core-call wall times, rounded to
six decimal places in milliseconds.

| Width | Recipe | $r$ | $d$ | Committed events | Visits | Core ms |
|---:|---|---:|---:|---:|---:|---:|
| 2048 | Equal gaps | 4 | 4 | 8 | 12 | 0.302458 |
| 2048 | Reflected gaps | 4 | 4 | 8 | 12 | 0.631792 |
| 2048 | Halfturn grid | 16 | 16 | 32 | 48 | 1.683083 |
| 2048 | Triple grid | 16 | 1 | 32 | 95 | 1.278167 |
| 2048 | Triple nonuniform | 6 | 1 | 12 | 31 | 0.780667 |
| 2048 | Signed common | 16 | 1 | 32 | 95 | 1.687250 |
| 4096 | Equal gaps | 4 | 4 | 8 | 12 | 0.240375 |
| 4096 | Reflected gaps | 4 | 4 | 8 | 12 | 1.213375 |
| 4096 | Halfturn grid | 32 | 32 | 64 | 96 | 3.999041 |
| 4096 | Triple grid | 32 | 1 | 64 | 196 | 4.638208 |
| 4096 | Triple nonuniform | 6 | 1 | 12 | 31 | 1.394666 |
| 4096 | Signed common | 32 | 1 | 64 | 196 | 7.808208 |

The grid recipes use $r=h/128$, so their tested atom counts scale with
the width. The gaps and nonuniform recipes retain the fixed public
endpoints in the plan. The signed-common request has the same relative
scale three as the triple grid, while checking a different physical
witness map. All wide components were unforced; wide OUT cases are not
claimed. Forced components were exercised in the literal small suite.

The wide phase committed 344 events, visited 836 selected atoms, retained
344 output-vertex incidences and completed 408 membership probes. All
24 inverse helper calls completed. Large domain sizes did not require
expanding their elements. The observed dimensions establish only these
pairwise intersections, not that their common functions supply a useful
arithmetic target relation.

## Separate work, storage and timing ledgers

| Recorded layer | Small | Wide |
|---|---:|---:|
| Core operational selected bit work | 50,695,231 | 473,345,615,817 |
| Core diagnostic prepaid work | 24,379,392 | 1,572,864 |
| Total of those two charges | 75,074,623 | 473,347,188,681 |
| Independent audit selected bit work | 1,536,763,536 | 130,066,109,908,480 |
| Independent audit operations | 21,076 | 38,524 |
| Loading selected bit work | 24,121,632,768 | 24,132,892,352 |
| Packaging snapshot inside summary | 857,306,496 | 1,482,013,109,504 |
| Packaging after final summary/hash | 876,499,552 | 1,482,017,558,240 |
| Maximum core logical payload bits | 1,308,353 | 20,987,135 |
| Maximum audit logical payload bits | 8,619,616 | 81,598,976 |
| Loading logical payload bits | 29,943,232 | 35,199,744 |
| Sum of core-call seconds | 0.018812030 | 0.025657290 |
| Recorded phase seconds | 0.314452500 | 0.418139916 |

Selected bit-work counters are the declared conservative proxies, not
measured instructions. The helper's descriptive inversion proxies total
45,541 and 2,748,216,328 respectively; they are already covered by the
core's prepaid helper work and are not added again. The small diagnostic
total excludes the three constructor rejections that created no core
invocation. Loading pays for the full declaration, which contains both
phase recipes, including the wide integers.

Core payload is a per-call maximum in the phase summary. The audit's
separate per-case arena is reserved before dense matrices and replay
scratch. A separate 64,000,000-bit recipe arena and $10^8$ prepaid recipe
work are recorded during each declaration reconstruction. Loading and
JSON/archive buffers have their own policies. None of these logical
layers is a Python RSS measurement.

Phase time includes in-phase binding/loading, calls, audit, progress
output and archive closure. It stops before final summary serialization
and hashing, and excludes interpreter startup, preparation, declaration
and the later read-only artifact audit. No separate audit-only wall time
was retained. These fixed small-atom recipes do not measure a worst-case
asymptotic runtime or the cost of a complete all-scale menu.

The [closing transcript](../code/results/sparse-copy-intersection-closing-ledgers.json)
retains preparation's 1,090,357,728 packaging units and declaration's
265,716,189,856 packaging plus 1,292,928 loading units. Final small-summary
writing/hash added 65,749 emitted bytes and 19,193,056 packaging units;
the wide summary added 7,372 bytes and 4,448,736 units. These closing
costs are retained rather than inferred from the earlier snapshots.

## Archive integrity and reproducibility

| Archive | Records | Decoded bytes | Compressed bytes | Compressed SHA-256 |
|---|---:|---:|---:|---|
| Preparation | 1 | 1,347 | 784 | `74b7d63cc97d21bb9d3ac42537b16d94d2e4832ec485493d857d05f1a693c865` |
| Small | 189 | 918,430 | 42,606 | `a4ac457dba9575b61576180ad16ccad81eecb53b2afa2ff90bb6f46772098f95` |
| Wide | 12 | 2,104,004 | 442,934 | `44d06e374d3f8ae30951e4f8ce11604ae476c9cfe9d6a23f51cb756395602f1b` |

Each archive has one chunk. Its manifest also records the independent
decoded-stream hash and exact raw offsets. A bounded read-only audit
verified all source/specification and preparation/declaration bindings,
all compressed and decoded hashes and lengths, all 201 ordered numerical
records against the declared cases and summary checks, aggregate core
and helper ledgers, cumulative audit snapshots and four closing bindings.
It did not rerun any core, helper or arithmetic reference.

The reviewed `prepare`, `declare`, `small --execute` and `large --execute`
commands are documented in the frozen plan. Their immutable destinations
already exist; the driver refuses to overwrite them. A future numerical
version requires its own review, declaration and destinations. No further
call belongs to this completed protocol.
