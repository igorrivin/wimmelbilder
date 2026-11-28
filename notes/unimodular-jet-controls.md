# Supplied unimodular generating-function controls

The first declared run passed all 140 small checks and all 26 large
checks. The actual degree-2048 and degree-4096 field cases both returned
Laurent constant one with all negative coefficients zero. These are
specializations of supplied eight-term lattice-parallelepiped identities;
no general carry-polytope decomposition or factor prefix was acquired.

## 1. Frozen protocol and preparation

The [source contract](unimodular-jet-specialization-plan.md) and
[independent control plan](unimodular-jet-checker-plan.md) preceded every
producer and reference call. The producer stayed unchanged throughout.
The checker received static review, then one final pre-run change moved
the completed-field-level assertion above its empty-prefix return.
There was no arithmetic calibration, failed numerical attempt, repair,
retry or outcome-dependent cap increase.

The metadata-only preparation made two JSON round trips, rejected three
nonfinite floats and exercised one byte cap. It retained separate loading
and packaging ledgers, with zero producer or reference-arithmetic calls.
The subsequent immutable declaration bound eight source files, two plans
and that preparation record. Small execution occurred once; large execution
occurred once after review of the successful small result and archive.

| Artifact | SHA-256 |
| --- | --- |
| [Producer](../code/unimodular_jet_specialization.py) | `1448c8d7941e683f2bd57ad00e8fcd4aa2ed7d1f212b189ded1f1cd862d436cb` |
| [Independent checker](../code/check_unimodular_jet_specialization.py) | `04d107ffbee937f61043c65e8d98fafb5968e0e42406923074d1afc44079a476` |
| [Preparation](../code/results/unimodular-jet-preparation.json) | `3df3e3b0b2c8f5105634b7b3c83ae5e99b7e035ea0b6b8b5def8570c5149c12d` |
| [Declaration](../code/results/unimodular-jet-declaration.json) | `5d3b55948f0c1fe192959db8e405fb47c7b232c88e7f0600ae2d10992c36faab` |
| [Small result](../code/results/unimodular-jet-small.json) | `58dfe9e0bb4538c1847d6a2d594130042b2a69cf8ad51997779b95d38857cf50` |
| [Large result](../code/results/unimodular-jet-large.json) | `32abc3f5f3e1cce9359b96def7d89f849ea9565b442705751986bc0999bdafd6` |

## 2. Small outcomes

The 140 calls comprise 90 boxes over all 15 nonzero points of GF(16),
ten named rational/polynomial cases, twenty invalid calls and twenty
active-cap cases. Outcomes were exactly:

| Outcome | Calls |
| --- | ---: |
| Complete arithmetic | 100 |
| Invalid-input diagnostic | 19 |
| Malformed-cap rejection before construction | 1 |
| Expected resource exit | 20 |

All four pole orders appeared among the 738 completed term certificates:
108 of order zero, 212 of order one, 369 of order two and 49 of order
three. The checker performed 95 independent finite-polynomial/Laurent-
polynomial oracles, including 1,080 literal lattice points across the
tiny boxes. The uncancelled-pole cases correctly retained nonzero negative
Laurent coefficients; arithmetic completion was not mislabeled polynomial
regularity. Invalid cases included primitive but non-unimodular rays.

The capped cases checked retained field/cache/arithmetic prefixes and
omission of final coefficient fields. They do not claim exhaustive
coverage of every possible cap position. No invalid or capped outcome
was interpreted as a zero value.

## 3. Wide exponents and actual large fields

Twenty-four calls used 2048/4096-bit exponent recipes in GF(16), with
identity, signed and sheared bases, two forms and points one/two. All
completed and agreed with their closed geometric-sum oracles. Their
small field does not provide a faithful fingerprint for an arbitrary
2048/4096-bit polynomial family.

The two remaining calls constructed the actual polynomial-basis fields
of degree 2048 and 4096. Their point was one, all three denominators
were singular, and all box lengths were odd. The independent final-value
oracle was therefore one. The cached field inverses, denominator jets,
regularized products and cancellation were also checked in those actual
fields. This exercises large-field normalization at this declared point;
it is not a generic-point timing claim.

| Group | Complete / calls | Producer logical bit work | Producer seconds |
| --- | ---: | ---: | ---: |
| Wide exponents, GF(16) | 24 / 24 | 1,018,548,511,776 | 0.060 |
| Actual degree 2048 | 1 / 1 | 636,573,769,490 | 7.568 |
| Actual degree 4096 | 1 / 1 | 4,741,572,579,603 | 49.652 |

Both actual-field constants were one and all three negative Laurent
coefficients were zero. All 26 large calls had zero producer lattice-point
enumeration, and their independent oracles did not enumerate the huge
boxes. Their large dimensions and exponent widths are component controls,
not supplied semiprime factorizations or factor-prefix successes.

## 4. Cost and archive accounting

The phases used one cumulative independent reference ledger each. Reference
field construction was shared by degree; each producer call paid its own
field construction. The independent arithmetic used homogeneous-Horner
Q construction, polynomial extended Euclid, coefficient-diagonal products
and generalized integer binomials, rather than producer mod-eight powering.

| Phase | Producer bit work | Reference operations | Reference selected bit work | Packaging before final write |
| --- | ---: | ---: | ---: | ---: |
| Small | 3,195,278,325 | 1,833,115 | 9,911,478,047 | 483,763,200 |
| Large | 6,396,694,860,869 | 26,363,846 | 3,790,510,725,369 | 1,175,465,473,056 |

The printed closing packaging totals, including the final summary and its
hash, were 498,637,248 and 1,175,472,068,160 respectively. The summaries'
own pre-write ledgers necessarily exclude that last write. Metadata
preparation's closing packaging total was 4,328,457,184; declaration
construction/hash/serialization used 37,501,664. Their loading and rejection
ledgers remain separately retained in the preparation artifact.

The phase elapsed times were 1.565 and 79.377 seconds, including producer,
independent replay and ordinary in-phase publication work. They exclude
the final summary write and later read-only integrity scans. Summed producer
times were 0.208 and 57.280 seconds. No timings are extrapolated to a
general lattice acquisition algorithm or expected factorization time.

The declared reference ceilings were 200 million operations, $10^{17}$
selected bit work and 512 million reserved bits per phase. Each large
producer retained its declared $10^{16}$ bit-work cap, and the separate
whole-phase producer guard was $5\cdot10^{16}$. An individual large producer
cap would have been retained before proceeding to the next recipe;
an audit, packaging or whole-phase guard failure would have stopped the
remaining calls. Neither occurred. Logical reservation peaks are not
measurements of Python process RAM.

| Archive | Records / chunks | Raw bytes | Compressed bytes |
| --- | ---: | ---: | ---: |
| Small | 140 / 1 | 853,299 | 34,756 |
| Large | 26 / 1 | 1,688,886 | 135,265 |

After each terminal exit, read-only checks verified the bound sources,
plans and declaration, compressed and decompressed archive hashes, raw
offsets, record indices, statuses and summed producer ledgers. Large also
bound the accepted small summary and archive. No producer or reference
arithmetic was repeated for these scans. All full per-call certificates,
including the expected small resource/invalid outcomes, remain archived.

## 5. Exact scope and reproduction

The checker verifies compact certificate equations and independent declared
values, not every implementation loop or every possible input. The signed
integer generating-function identities were supplied by the explicit box
recipes. Primitive/saturated ray validation does not itself certify a
decomposition of a general polytope. The checked first-order and mod-eight
algebraic results do not constitute a Lean verification of the Python code.

These results establish bounded exact specialization of the supplied
identities at the declared nonzero field points. Whether a supplied rational
sum is a polynomial, or equals the generating polynomial of a desired
lattice set, remains a caller obligation; cancellation at one point alone
does not prove either. The general lattice-acquisition compiler,
coefficient-family growth and factor-prefix readout remain separate tasks.

The fixed commands are, in order:

```sh
python3 code/check_unimodular_jet_specialization.py prepare
python3 code/check_unimodular_jet_specialization.py declare
python3 code/check_unimodular_jet_specialization.py small
python3 code/check_unimodular_jet_specialization.py large
```

They refuse occupied destinations. Reproduction therefore requires a
separate copy containing the bound sources and plans, with a fresh
`code/results` destination; never delete or overwrite the published
artifacts to rerun them. Successful progress snapshots are
intermediate files; the terminal summaries and complete archive manifests
are the retained outcomes. No further numerical run is implied here.
