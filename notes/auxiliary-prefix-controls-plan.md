# Auxiliary-prefix and conditional length-class controls: sealed protocol

This is the **reviewed, sealed protocol** for the once-only gated stages.
At sealing, no preparation, declaration, producer, helper or arithmetic-reference
call had run for this protocol. Root owns execution and reviews each stage
before starting the next. The core, checker, recipes, budgets and both plans
are held fixed; prior frozen experiments are neither changed nor rerun.

The interface is
`readout_auxiliary_prefix(N, retained_cuts, target_cut,
auxiliary_endpoints=(), excluded_labels=0, class_h=None, caps=None)`.
Auxiliary endpoints refine full-cell coordinates but do not change the
original safe source/window labels. Class mode supplies the additional
factor-in-class promise. The construction and its limits are explained in
[the prospective refinement note](auxiliary-full-partition-refinement.md).

## 1. Fixed public packet recipe

Let $K=2^n$, $P=K/2$. Multiplication by three on odd integers corresponds to
$f_3(v)=3v+1\bmod P$ on odd indices. For an actual odd-index interval
$[a,b)$, its inverse image is the union, for $j=0,1,2$, of

$$
 \left[
 \left\lceil\frac{a+jP-1}{3}\right\rceil,
 \left\lceil\frac{b+jP-1}{3}\right\rceil
 \right)\cap[0,P).
$$

Discard empty pieces and add both endpoints as physical endpoints $2u$.
The source-only tier uses the actual upper safe source child; the next tier
also uses its actual cofactor window. Retain raw recipe pieces and their
endpoint provenance before deduplication. Signed ceiling arithmetic,
clipping, disjointness, image equality and point counts are paid reference
checks. Small cases additionally verify every physical odd point.

This integrates the known three-band packet family from
[odd-mask product alignment](odd-mask-product-alignment.md), now on the
preserved local query masks. It does not replace them with an unrelated
global quarter interval or claim a new packet theorem. No scale search,
random auxiliary endpoints or post-outcome alternate multiplier is used.

## 2. Thirty fixed small entries

Use only N=143=11·13 and N=899=29·31. Factor metadata belongs to the
independent oracle; producer inputs contain only the declared public request.
Unless stated otherwise, exclusions are zero and all caps are the common
expanded dictionary described below.

Five global promised cases use N=143, retained source cut `[9]` and target 9:

| Label | Auxiliary physical endpoints | Required mathematical check |
|---|---|---|
| global-base | `[]` | Complete original local space; D for `[9,11]×[13,15]` unreadable in point baseline |
| global-target-point | `[14]` | Same original labels; strict point-baseline gain and original safe query value 1 |
| global-source-point | `[10]` | Splits the full source cell, not the original query label; original query value 1 |
| global-duplicates | `[0,256,14,14]` | Same effective partition/menu as target-point case; raw order/duplicates retained |
| global-packet | Three-preimage endpoints of actual upper source `[9,11]` | Complete literal comparison; no prescribed positive gain |

Six more promised cases use N=899 and class index h=4, whose class is
`[16,29]`, with seven odd points. The three nested median trials use target
24 and no retained source cuts; the actual upper child is `[24,29]` with
its own safe cofactor window.

| Label | Request | Required check |
|---|---|---|
| class-base | target 24, no auxiliary cuts | Both children have mass ≥3; A/B baseline no gain |
| class-source-packet | target 24, upper-source preimages | Complete same-q local relation/value space |
| class-both-packets | target 24, upper-source and upper-window preimages | Nested auxiliary partition; complete same-q space |
| class-all | retained `[2,8,16,30]`, target 2, no auxiliary cuts | Outside retained cuts do not split class; safe query is 1 |
| class-empty-query | same retained cuts, target 30 | Safe query is 0 |
| class-auxiliary-source | target 24, auxiliary `[18]` | Full-cell split inside original lower source; original q stays 2 |

The twelfth functional entry is explicitly **outside the class promise**:
N=143, h=1, retained cuts `[]`, target 2, no auxiliary endpoints. Its class
`[2,3]` does not contain the smaller factor. The actual class count is zero;
the supplied count-one row conflicts with the acquired point/range data.
Require `inconsistent_selected_rows` and retain its contradictory selected
row/projection prefix. Do not assert an original-truth or complete-menu
answer under this false premise. This narrowly chosen negative control does
not assert that every wrong class is detected by the lazy algorithm.

Ten further entries check the new contract:

| Family | Invalid value | Expected outcome |
|---|---|---|
| Auxiliary container | `{}` | `invalid_input` |
| Auxiliary boolean | `[True]` | `invalid_input` |
| Auxiliary negative | `[-1]` | `invalid_input` |
| Auxiliary above modulus, N=143 | `[257]` | `invalid_input` |
| Class zero | `class_h=0` | `invalid_input` |
| Class boolean | `class_h=True` | `invalid_input` |
| Class above source range, N=899 | `class_h=5` | `invalid_input` |
| Class negative | `class_h=-1` | `invalid_input` |
| Extra cap negative | `max_auxiliary_endpoints=-1` | constructor `ValueError` |
| Extra cap wider than 64 bits | `max_auxiliary_endpoints=1<<65` | constructor `ValueError` |

Eight active-cap controls use the global-base request, except that the two
auxiliary-count cases supply the stated endpoints:

| Override | Auxiliary endpoints | Required retained boundary |
|---|---|---|
| `max_auxiliary_endpoints=0` | `[14]` | Exact raw-count rejection |
| `max_auxiliary_endpoints=1` | `[14,14]` | Raw count, before deduplication |
| `max_cells=0` | `[]` | Acquired partition before cell guard |
| `max_variables=0` | `[]` | Acquired partition and variable count |
| `max_rows=1` | `[]` | Promise-row prefix |
| `max_primitive_calls=0` | `[]` | Entered public-point stage before a primitive record is created |
| `max_sparse_calls=0` | `[]` | Unresolved local query reaches first nonidentity sparse child guard |
| `max_bit_work=0` | `[]` | Rejected first positive work precharge |

These are 11 promised functional calls, one negative-premise call, eight
invalid-data calls, two constructor calls and eight cap calls: **30 total**.
Static core/checker review confirmed each exact cap entry point before
sealing; there is no execution-based threshold adjustment.

## 3. Six actual-width class trials

Reuse exactly the two existing certified models in
`code/fixtures/orders-inputs.json`, widths 2048 and 4096, bound together with
`code/results/prefix-parity-reduction-checks.json`. Reuse the saved checked
prime certificates; do not rerun primality or construct/factor new inputs.
The public recipe is $h=n/2-1$. Both supplied factors in each existing model
have bit length $n/2$, so the smaller factor is in this class. The fixture
certification supplies that additional promise for this research control;
it is not a general class-selection algorithm.

Acquire class endpoints and odd mass $M$, choose the fixed median candidate
rank $j=\lceil M/2\rceil$, and cut immediately after its odd candidate.
This is a central rank determined only by the public class geometry. At each
width invoke exactly:

1. the class median query without auxiliary endpoints;
2. the same query with three-preimage endpoints of its upper source child;
3. the same query with preimages of both that child and its safe window.

There are **six wide calls**, with no endpoint or multiplier chosen from
observed outcomes. The class source/window labels and query are identical
across each nested three-case group. The initial complete-query geometry has
constant size: conservatively E≤24, q=2, even at actual 2048/4096-bit N.
The source and cofactor intervals remain the true public intervals; there is
no small surrogate domain or geometry-only zero-variable cap.

These calls are intended to complete. A producer resource exit remains a
paid prefix-audited diagnostic and the next fixed wide case is attempted.
It supplies no completed target answer. An audit, integrity or packaging
failure stops the suffix with all acquired evidence. No failed case is
retried or repaired. The no-auxiliary baseline has its exact mass/no-readout
prediction when M≥7; no positive C gain is required or predicted.

## 4. Independent oracle and replay

At small width, literally enumerate odd ordered pairs and every odd scale.
Construct overlap components independently and enumerate their diagonal and
polar generators, then compare the entire original-valued A/B/C relation
space on all $2^q$ target combinations and the one-hot candidate sets. Use
explicit point-star rows, independent lowest-pivot elimination and the graph
baseline criterion. This must detect a wrong projection constant or an
auxiliary refinement that silently changes the original labels.

At wide width, no unit-domain enumeration is allowed. Independently acquire
the complete endpoint catalogue by the elementary congruences, including the
constant-domain case. Reconstruct each full overlap-component partition by
an independent bipartite BFS: test exact floor-reciprocity overlap counts
only against not-yet-visited opposite vertices. This is complete BFS and
tests at most E² pairs per scale, while avoiding unnecessary internal-edge
counts. The graph oracle does not use the producer's seal flag or component
labels to decide its answer. Full catalogue row spans and all local target
combinations are then checked as at small width.

Use distinct reference inverse arithmetic (`pow` with exponent −1) and
bounded binary lifting for root sets, with explicit final root checks and
charged exact-key caches. Dependent row values may be inferred only from
already verified valued rows and the actual-kernel consistency of the
promised fixtures; a newly independent diagonal requires its root constant.
No such consistency shortcut applies to the false-class control.

Replay all acquired geometry/auxiliary prefixes, sparse certificates,
primitive returns, original and projected rows, proof DAGs, separator
hit/miss bins and selected constants, one-hot records and semantic exclusions.
Auxiliary cuts must preserve source/window/q equality, and nested tiers must
preserve the original query family. Partial results are checked only to
their reached boundaries. Reuse immutable framing and reference primitives
selectively; do not mutate their modules or call their old drivers.

## 5. Fixed budgets and gate sequence

Common overrides are `max_source_cells=8`, `max_cells=32`,
`max_variables=1024`, `max_retained_cuts=16`,
`max_auxiliary_endpoints=32`, `max_raw_candidates=4096`,
`max_scales=4096` and `max_sparse_calls=4096`. Other producer caps remain the
reviewed defaults, including $10^{18}$ selected bit work, one billion
certificate bits and two billion logical payload bits per invocation.

The scale and child ceilings match the 4E² raw-candidate bound for E≤32;
this is an a priori catalogue-size bound, not a runtime completion guarantee.

The independent reference ceiling is two billion charged operations and
$10^{20}$ selected bit work per phase, with four billion logical payload
bits; code must reserve its geometry/graph/basis scratch before allocation.
The two-billion operation ceiling is a stop, not a promised completion
bound. Sparse controls already exercised 4096-bit graphs with up to 32 atoms;
the new trials have fewer atoms but many more distinct scales. All their
additional counts, roots, cache acquisition and proof reductions are charged.
Prior timings are not treated as a prediction for generic wide scales.

Reuse bounded structural certificate shards, a 2 MiB record limit, 32 MiB
raw chunks, 256 MiB per-case archives and 2 GiB per phase. Metadata is bounded
at 8 MiB. Separate main, emergency-archive and final-capsule ledgers prevent
an exhausted normal budget from silently consuming the failure-emission
allowance. A 7,200-second phase guard is checked between bounded stages;
it is not an interrupting timeout inside a call. Exact additional policy,
loading, sharding and packaging budgets and all source hashes will be sealed
with the reviewed checker, before any invocation.

Four fresh gated stages are fixed for
`code/check_auxiliary_prefix_alignment.py`: `prepare`, `declare`, `small`,
`large`. Preparation is metadata-only; declaration requires an actual bounded
serialization round trip. Large requires the bound successful 30-entry
small summary and archive manifests. Every call has a parent entry charge,
including constructor rejections, and its acquired result is archived before
independent replay. All outputs use new `auxiliary-prefix-alignment-*` paths.
Root alone will execute the approved phases, once each, with no retries.

Observed outcomes will belong in a separate controls note and saved artifacts.
Even a correct-class success would not establish the $LQ/\eta$ general
selector hypotheses, a uniform useful-gain law or an expected factoring bound.

## 6. Concrete checker and accounting boundary

The checker is `code/check_auxiliary_prefix_alignment.py`. Its explicit CLI
is enabled after final static review; availability does not bypass the stage
gates. The four commands, run only by root after the preceding gate is reviewed, are:

```text
python3 code/check_auxiliary_prefix_alignment.py prepare
python3 code/check_auxiliary_prefix_alignment.py declare
python3 code/check_auxiliary_prefix_alignment.py small
python3 code/check_auxiliary_prefix_alignment.py large
```

The new reference retains a partial wide truth vector containing **only**
identity-diagonal and point-star constants. It never evaluates an arbitrary
wide rectangle against this vector. Margins, range zeros, the supplied
promise, and alignment roots have their separate exact value rules. The
forest oracle uses only the known diagonal/edge entries. New independent
alignment diagonals acquire a binary-lifted root constant; dependent ones
use an already verified valued span under the genuine fixture promise.
At small width all these values additionally face the full literal kernel.

The sparse certificate adapter replays the frozen boundary/probe/DSU checks,
but uses the independently reconstructed full-partition BFS components as
its complete graph oracle. Full partition coverage means there are no OUT
vertices. It checks minimum active selection, every returned boundary and
point witness, committed and pending seals, root labels and all work-prefix
counters; it does not rebuild an unnecessary dense overlap-count matrix.
The full reference menu is acquired independently of the producer's lazy
visited subset. Every completed separator miss is checked against that full
reference menu.

A 64-million-bit persistent summary arena and a 64-million-bit recipe/policy
arena are reserved. Per-case scratch is reserved before geometry or graph
construction; class geometry uses a one-source-interval bound, not the bit
width as an interval count. Persistent graph/cached integer/row/proof storage
has its own precharges, and the logical live counter is released only after
an acquired outcome has been archived and checked. These are conservative
logical selected-work/storage charges, not measured RSS or an accounting of
every Python allocation.

Public fixture loading and deterministic endpoint recipe construction are
part of declaration preparation, never producer or primitive calls. Each
construction has a separately retained operation ledger within a prepaid
$10^{12}$ selected-bit allowance and a 64-million-bit recipe reservation;
that contained ledger is not added again. No literal packet/reference tests
run during declaration. Arithmetic phases check every saved packet recipe
independently, including literal membership at small width.

The main reference, metadata-loading, framing, and parent-entry/recipe-policy
ledgers are distinct and retained. Each bounded auxiliary ledger uses the
listed two-billion-operation, $10^{20}$-bit-work, four-billion-logical-bit
ceilings; the main reference uses one cumulative ledger across the entire
phase and all nested graph replays. Normal packaging additionally has a
whole-phase $10^{18}$ selected-bit and 500-million-JSON-object guard. The
frozen writer has per-ledger $10^{16}$ selected-bit and 20-million-object
limits, maximum container size 10,000, integer tokens of at most 16,384 bits,
and the 2 MiB/8 MiB/32 MiB/256 MiB record/metadata/chunk/archive limits above.
Framing has a 128 KiB subtree bound, 32-item slices, depth 48 and at most one
million shard nodes. Metadata preparation deliberately forces and checks
slice records, then tests three nonfinite rejections and integer/byte caps.

Every declared invocation prepays 1,048,576 parent-entry bits, including
constructor rejections before the producer meter exists. The cumulative
producer ceiling is $10^{20}$ selected bits, keeping its diagnostic allowance
separate from operational selected work. The failure archive has its own
bounded framing ledger and $10^{14}$ packaging allowance; the final failure
capsule has a different $10^{14}$ packaging ledger. Neither enlarges the
exhausted normal budget. Pending suffixes explicitly include the active case;
entry/index/completion fields determine which calls were actually attempted.
Final summary serialization/closing counters are printed after the saved
snapshot and must be retained with the final CLI transcript.

Preparation binds every source and creates fresh metadata artifacts.
Declaration binds both plans, both existing certified fixtures, preparation,
all 30/6 requests and cap dictionaries, and checks equality through the
actual bounded JSON encoder/decoder. No new file is allowed to overwrite an
old result. The source and both plans become immutable at declaration.
