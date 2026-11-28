# Fixed controls for sparse copy intersections

This is a source-only protocol for
[`sparse_copy_intersection.py`](../code/sparse_copy_intersection.py), with
independent driver
[`check_sparse_copy_intersection.py`](../code/check_sparse_copy_intersection.py).
No core, inverse helper, arithmetic reference, metadata preparation or
declaration has been invoked while preparing this plan. Source review and
syntax compilation precede the separate preparation/declaration gate.
After declaration, all source, specification, recipes and caps are frozen.

The [implementation contract](sparse-copy-intersection-implementation.md)
specifies the core's actual scope. These controls acquire pairwise copy
intersection bases, not full joint-copy dependencies, Gram rows, a useful
prefix gain or an expected-work law. No old numerical protocol is rerun.

## 1. Fixed calls

The small phase has **189** calls:

* 148 exhaustive regular calls. For odd-index domain sizes $P=1,2,4$,
  enumerate every ordered family of nonempty disjoint intervals, including
  the empty family and adjacent distinct atoms. There are respectively
  $2,5,34$ families. For each use every odd relative scale modulo $2P$
  as the left scale and right scale one. Thus the count is
  $2\cdot1+5\cdot2+34\cdot4=148$.
* Twelve regular cases: four fixed recipes at each width $h=4,5,6$.
  These are equal common scales on a gapped support, signed/noncanonical
  scales on three intervals, alternating singleton atoms, and a full
  three-atom partition with halfturn/reflection scales. Exact endpoints
  and signed integers appear in `recipes('small')` and the declaration.
* Fifteen active zero-cap cases, one per `DEFAULT_CAPS` key, all on
  $h=3$, atoms $[0,1),[1,2)$, and scales one. The width, atom, queue,
  boundary, membership, output, payload, certificate and work guards are
  all reached by this fixed example.
* Three later caps on that same example: `max_comparisons=1`,
  `max_output_components=1`, and `max_total_terms=4`. The first and third
  preserve the first merge; the second preserves the first completed
  sealed component and stops while preparing the second seal.
* Eight invalid-data calls: zero width, Boolean width, a width parameter
  $2^{65}$, a string instead of the atom list, an empty interval,
  overlapping intervals, an even left scale and a string right scale.
  Three constructor controls use an unknown cap key, negative `max_atoms`,
  and a cap value $2^{65}$.

The required small outcome counts are 160 complete, 18 resource limits,
eight `invalid_input`, and three constructor `ValueError` records.
Every cap must identify its exact named cause, limit and rejected request.
These are requirements fixed before calls, not observed outcomes.

The large phase has **12** regular calls, six at each $h=2048,4096$.
Write $K=2^h$, $P=K/2$, $r=h/128$ and $s=P/r$. Use:

| Name | Atom family | Left/right scales |
|---|---|---|
| Equal gaps | $[0,P/8),[P/4,3P/8),[5P/8,3P/4),[7P/8,P)$ | $5,5$ |
| Reflected gaps | Same four atoms | $-1,1$ |
| Halfturn grid | $[js,(j+1)s)$, $0\le j<r$ | $P+1,1$ |
| Triple grid | Same uniform grid | $3,1$ |
| Triple nonuniform | Cuts $0,P/16,P/4,P/2,5P/8,7P/8,P$ | $3,1$ |
| Signed common | Same uniform grid | $-3(K+5),-(K+5)$ |

Thus three recipes per width have atom counts linear in the numerical
width: 16 and 32 atoms. This exercises member sharing and many component
decisions while retaining bounded output records. The signed-common case
has relative scale three but a different physical coordinate map. All
large requests use the unchanged default core caps and require complete
outputs. There is no inverse-graph evaluation, finite field, factorization
promise, or enumeration of a wide modular domain.

## 2. Independent reference and replay

The small oracle constructs every overlap count by literal odd-index
membership. It independently checks those same counts with Euclidean
floor reciprocity. If
$\beta=b^{-1}a\bmod K$ and $c=(\beta-1)/2$, the overlap of left
$[l,u)$ and right $[L,U)$ is

$$
 \sum_{j=l}^{u-1}
 \left(\left\lfloor\frac{\beta j+c+P-L}{P}\right\rfloor
       -\left\lfloor\frac{\beta j+c+P-U}{P}\right\rfloor\right).
$$

The wide oracle uses this floor formula for **every** atom pair.
Its Euclidean reciprocity implementation is separate from the producer,
which uses sparse integer boundary comparisons and never calls a floor
counter. Built-in exact modular inverses, with a conservative cubic
precharge, are independent of the producer's frozen Newton helper.

From the count matrix, breadth-first graph traversal constructs every
connected component. Row/column deficits mark atoms meeting an opposite
outside region. The components not touching such a vertex give the full
reference intersection basis; all others are forced. This dense reference
is deliberately quadratic in atom count and is paid separately from the
sparse producer. The wide recipe therefore has at most 1,024 atom-pair
counts per call.

Replay reconstructs the producer's linked member ordering and checks:

* the minimum-size active component and minimum-label tie break;
* the separately assembled integer boundaries and actual first nonzero
  grouped coefficient, including exact early-exit counters;
* every returned membership probe, physical crossing point, merge/OUT
  decision and union-by-size update;
* every sealed component against the independently acquired full graph;
* completed and pending comparison prefixes, including a prepared output
  component whose final commit charge failed;
* exact entered/completed/committed counters, helper normalization and
  descriptive Newton-ledger totals, certificate/input prefixes, resource
  rejection and final-answer suppression.

The reference recomputes boundaries from the supplied atom families; it
does not accept the producer's seal flag as proof of closure. Only a
complete output is compared as a complete intersection. A cap after
selection but before pending-record allocation, and a finalization cap
after all events, are represented as resource prefixes, never as final
dimensions. The declared active/late controls need not trigger every
syntactically possible interruption point.

## 3. Separate fixed budgets

Both phases use one cumulative independent audit ledger with limits:

| Quantity | Limit |
|---|---:|
| Reference operations | $10^8$ |
| Selected audit bit work | $10^{18}$ |
| Logical audit payload | 512,000,000 bits |
| Admitted integer width | 16,384 bits |
| Input/summary decode | 8 MiB per file |
| Phase elapsed guard | 1,800 seconds |
| Summed core charged plus diagnostic work | $10^{19}$ |
| Recipe acquisition prepaid work | $10^8$ |
| Recipe construction arena | 64,000,000 bits |

The fixed recipe arena is reserved in the packaging ledger before either
case list is constructed. It covers both recipe lists and their temporary
construction. Loaded metadata has its own bounded decoder ledger. Before
graph matrices, reference counters, groups or replay scratch are allocated,
each case reserves

$$
                 8{,}000{,}000+16(r+1)^2(h+128)
$$

logical bits. It is released only after archival of that acquired result.
The wide maximum uses $r=32,h=4096$. These are conservative logical
reservations, not measured Python RSS; core, recipe, loading and archive
storage remain separate layers. All floor iterations, point inverses,
literal tests, graph visits and coefficient processing have explicit
audit charges. No reference result is supplied by the producer's helper.

The frozen `check_root_lift_packets.py` metadata/archive policy is reused
without mutation: 2 MiB per JSON record, 32 MiB raw chunks, 256 MiB total
raw archive, 8 MiB metadata, $10^{16}$ selected packaging work, and a
separate $10^{14}$ failure-emission ledger. Complete records retain the
whole producer result, checked metadata and cumulative reference ledger.
The grid sizes deliberately leave room for complete wide histories under
the 2 MiB record bound. Any packaging rejection remains a failed outcome;
it does not authorize a larger record or a second call.

The core's two helper calls are prepaid internally. Their returned
descriptive proxy is checked and retained but not added a second time to
core work. Each invocation's independent diagnostic allowance is included
in the summed-core ceiling. The summary retains additive costs and
per-call payload maxima. Final summary serialization and hashing are
excluded from the snapshot inside that same summary; the printed closing
ledger retains their actual additional costs.

## 4. Gates, failure retention and commands

Preparation performs six bounded metadata checks only: a finite-float,
wide-integer resource-prefix archive; three nonfinite-float rejections;
an over-width integer rejection; and a byte-cap rejection. It performs
zero core/helper/reference calls. Declaration binds all five source files,
the implementation contract and this plan, preparation and its archive,
expanded cap dictionaries, exact input lists and the failure policy.

All preparation, declaration, phase summary, progress, failure and archive
destinations must be fresh. The large phase additionally requires a bound
successful 189-call small summary under the same declaration, no small
failure capsule, and matching prior compressed-archive bindings. It does
not retry or recompute the small phase.

Each entered core call is counted before entry, its returned work is
adopted before checking, and its full result is archived before advancing.
An unexpected core status, reference failure, elapsed guard, summary
write failure or archive failure stops the remaining fixed suffix.
The bounded failure attempt retains the acquired result in the archive
when possible, paid ledgers, pending comparison metadata, partial archive
locators and unattempted labels. It uses the separate failure ledger even
if normal packaging was exhausted. Arbitrary filesystem failure cannot
be guaranteed to produce a capsule; no failure becomes a success.

After separate review and authorization, the commands are:

```sh
python3 code/check_sparse_copy_intersection.py prepare
python3 code/check_sparse_copy_intersection.py declare
python3 code/check_sparse_copy_intersection.py small --execute
python3 code/check_sparse_copy_intersection.py large --execute
```

Each phase is authorized separately, once only. No retry, repair, source
change, cap increase or outcome-dependent fixture replacement belongs to
this version. Numerical observations belong in a later controls note and
the retained result artifacts, not in the mathematical manuscript.
