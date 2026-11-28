# Public boundary-catalogue controls

The frozen checker completed the prescribed 46 small and four wide calls
once, with no retries or cap changes. All expected outcomes passed. The
four wide catalogue acquisitions completed; this checkpoint evaluates no
field fingerprints, support ranks, Gram entries or factor-prefix values.
It validates the public descriptor acquisition and its exact derived
function identities, not a gain or averaging law.

## Bound protocol and retained artifacts

The [control plan](boundary-gate-catalogue-controls-plan.md) and
[implementation note](boundary-gate-catalogue-implementation.md) describe
the interfaces, input recipes, independent oracles and resource model.
The executed bindings are:

| Item | SHA-256 |
|---|---|
| [Producer](../code/boundary_gate_catalogue.py) | `caa182ff7809d4ec201240d385a786d462e18c22c5127a822995663e58f4de22` |
| [Independent checker](../code/check_boundary_gate_catalogue.py) | `9c79d564eb3dbcd1fc453ae0e6254de28d16c44f9ae4da69e0d43dcc03b92148` |
| Implementation note | `58315f9fec21ab6180be97f60ef01953726876f5a595aaa80f5a3151e3ffa76f` |
| Control plan | `efb6c85e06bbc60624b1ce741f6c74616fff6756c73dc07ef1bf915052fc82d0` |
| [Metadata preparation](../code/results/boundary-gate-catalogue-preparation.json) | `ddb31a24b1fdcad2510c710f64c8f3286df3981d2f986ff753121b08917381e0` |
| [Declaration](../code/results/boundary-gate-catalogue-declaration.json) | `58acea2d86d75af567de5a39e57b009d4be17f612c3b7342464cb214dcebf61d` |
| [Small summary](../code/results/boundary-gate-catalogue-small.json) | `8c1cbc1c40dbc6f0a0cbb5c92f40be5696d7f5ed4131016d1a6f1e0d1f0a8d30` |
| [Wide summary](../code/results/boundary-gate-catalogue-wide.json) | `fa501013602e3967b6e9d5def837f91d70f275e181626c900b2a8004429d0022` |
| [Closing ledgers](../code/results/boundary-gate-catalogue-closing-ledgers.json) | `f1a5f35ad5cf9babf281ac50a91e1db5b56f415928c1aaf53fc487db892fcaa1` |

The declaration also binds the three immutable packaging/import
dependencies, every fully expanded producer cap dictionary, the checker
budgets and the exact call order. The wide phase accepted the bound small
summary and its compressed archive before calling the producer.
Preparation performed six metadata checks and zero producer/reference
arithmetic calls. No earlier experiment or source was changed.

## Small outcomes and checked prefixes

The 46 small calls comprise 30 completed regular inputs, four returned
invalid inputs, two expected constructor rejections and ten expected
resource exits. The regular family is every odd N from 5 through 63.
Six have an empty odd upper child and return empty catalogues. The other
24 complete acquisitions retain 512 raw descriptors, which are also 512
distinct descriptor triples counted across those calls. This count is
not a functional rank.

The checker independently enumerated the small odd scale pool, recovered
logarithms from the finite powers of three, and evaluated the original
guarded seed's orbit XOR at every odd point. It compared every emitted
descriptor with its two-carry signature, then checked both original and
translated guarded-carry coefficient maps. The completed small families
account for 320 derived function-map checks, including points outside
the original parent. No common-child pattern is asserted for the
translated tier.

All eight zero-cap controls stopped for their named cap, with the exact
rejected request and limit retained. At N=35, `max_log_steps=1` preserved
one committed digit, four baseline descriptors and no completed
logarithm. The separate `max_features=4` control preserved four completed
digits and the first completed logarithm, exponent 5 and endpoint 28,
then stopped before committing a new pool descriptor. Every capped
result omits the final catalogue answer while retaining its certificate
prefix. Across the whole small phase, including these prefixes, the
producer retained 524 descriptors, 81 completed logarithms and 301
completed digits; the entered digit count is also 301.

## Actual-width catalogue acquisition

Write K=2^h. Each row below is one independent default-cap call on an
actual h-bit odd input. No semiprime promise is supplied. The two formulas
are fixed arithmetic input recipes; their labels do not assert a kernel
parity or factoring outcome.

| h | N | Pool scales / completed logs | Base distinct descriptors | Final raw = distinct descriptors | Completed digits | Derived maps | Producer seconds |
|---:|---|---:|---:|---:|---:|---:|---:|
| 2048 | K/2+3 | 8 | 20 | 40 | 16,368 | 32 | 0.615592459 |
| 2048 | K−3 | 3 | 10 | 20 | 6,138 | 12 | 0.211099041 |
| 4096 | K/2+3 | 8 | 20 | 40 | 32,752 | 32 | 4.438066625 |
| 4096 | K−3 | 3 | 10 | 20 | 12,282 | 12 | 1.485286833 |

All four completed without a resource exit. Totals are 22 pool scales,
22 completed logarithms, 67,540 entered and completed digits, 120 final
raw/distinct descriptors and 88 derived function-map identities. The
base counts precede the acquired t_S-translation tier. All counts are
per-call acquisitions, with no unpriced cross-call cache reuse.

At these widths the independent checker did not enumerate the domain,
the scales outside the bounded pool, or the unit group. It checked the
complete pool endpoints and inequalities; independently recomputed the
retained logarithm powers and completed three-powers; replayed stable
descriptor deduplication and all coefficient vectors; and verified the
global carry signatures of the original and translated maps. Equality
of these elementary signatures proves equality of the whole functions.
This is a sufficient exact identity test, not a claim that the signature
system finds every linear dependency among arbitrary carries.

## Paid work, timing and storage layers

The producer selected-work totals in the four wide calls are respectively
44,861,981,241,728; 16,836,003,646,208;
337,433,916,520,832; and 126,586,154,062,592 bit-work units. The
phase ledgers keep independent reference work, loading and packaging
separate:

| Ledger or counter | Small | Wide |
|---|---:|---:|
| Producer selected bit work | 15,650,775,721 | 525,718,055,471,360 |
| Independent audit selected bit work | 128,457,691,136 | 393,272,571,018,800 |
| Audit operations | 250,663 | 5,140 |
| Audit literal iterations | 221,184 | 0 |
| Independent modular powers/inverses | 575 | 98 |
| Loading selected bit work | 246,618,880 | 247,929,088 |
| Packaging snapshot in summary | 1,159,983,040 | 556,690,593,152 |
| Packaging after final summary and hash | 1,164,588,000 | 556,692,937,824 |
| Maximum producer logical payload bits | 443,712 | 14,772,480 |
| Maximum audit logical payload bits | 2,346,208 | 26,739,216 |
| Loading logical payload bits | 2,361,856 | 4,206,912 |
| Sum of producer call seconds | 0.003302831 | 6.750044958 |
| Recorded phase seconds | 0.226306375 | 15.719909541 |

The selected-work counters are declared conservative arithmetic/storage
proxies, not measured processor instructions. Payload counters are
logical reservations, not Python RSS; the producer, audit, loaded
metadata and bounded JSON buffers are distinct layers. Producer payload
entries in phase summaries are maxima, while additive work and descriptor
counters are summed. Every producer reports zero field calls, Gram calls
and enumerated group elements. Independent small-domain enumeration is
charged to the audit instead. No root-readout or support-filter routine
was invoked.

The [closing-ledger record](../code/results/boundary-gate-catalogue-closing-ledgers.json)
retains the successful command outputs after final serialization and
hashing. Preparation closes at 4,310,851,584 selected packaging units.
Declaration closes at 3,725,226,336 packaging units and 135,552 loading
units. These are separate from either numerical phase. Final summary
writes add 12,445 bytes in the small phase and 3,265 bytes in the wide
phase, with corresponding selected-work increments of 4,604,960 and
2,344,672. Phase times include in-phase loading, acquisition, independent
audit, progress output and archive close; they stop before final summary
serialization/hash. They exclude preparation, declaration, interpreter
startup and this later read-only artifact audit. No separate audit-only
wall time was recorded.

## Artifact audit and interpretation

The small archive has one gzip chunk, 46 records, 249,539 decoded bytes
and 9,762 compressed bytes. The wide archive has one gzip chunk, four
records, 864,768 decoded bytes and 125,305 compressed bytes. Preparation
has one separate metadata record, 2,569 decoded bytes and 1,422 compressed
bytes. The immutable manifests retain compressed hashes, raw hashes,
offsets and whole-stream hashes.

A subsequent bounded read-only audit checked the declaration's five
source and two specification bindings, its preparation binding, the
accepted-small binding and all three compressed/decoded archive streams.
All 50 numerical records matched the declared inputs/caps/order and the
summary outcomes, reasons, timings and checked results. Additive producer
totals, payload maxima, audit counter prefixes and final audit ledgers
matched. The four closing-record bindings and post-summary byte
increments also matched. This inspection invoked no producer or
arithmetic oracle again.

`all_passed` means that every prescribed success, invalid-input and cap
outcome met the finite protocol. It does not imply that every small call
completed a catalogue. The wide result is stronger at its own scope:
all four complete public catalogues and their named function identities
were acquired. Neither conclusion establishes localized support, a new
valued tensor relation, factor-prefix progress, useful seed probability
or expected factoring work.
