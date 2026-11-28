# Independent controls for supplied unimodular jet specialization

This fixes the proposed recipes before any producer or reference arithmetic.
The new checker is `code/check_unimodular_jet_specialization.py`. The source
under test is frozen at `1448c8d7941e683f2bd57ad00e8fcd4aa2ed7d1f212b189ded1f1cd862d436cb`.
The [source contract](unimodular-jet-specialization-plan.md) remains unchanged.

## 1. Exactly 140 small calls

Ninety boxes use every nonzero point of the degree-four binary field,
three unimodular ray bases, and two integer linear forms. The bases are
the identity, `diag(-1,1,-1)`, and the columns `(1,1,0),(0,1,1),(0,0,1)`.
The forms are `(1,0,0)` and `(3,0,-4)`. Every box has lengths `(2,3,2)`,
shift `(-2,1,-1)` and scalar prefactor exponent `-3`. Its eight signed
corner terms are compared with both a literal twelve-point sum and an
independent product of three geometric sums. The completed regular
certificates must collectively exhibit pole orders zero through three.

Ten named controls cover an empty sum, positive and negative monomials,
a cancelling pair, uncancelled poles of orders one/two/three, a zero-length
box, a mixed monomial/pole, and a saturated two-ray rational term. A
nonzero negative Laurent coefficient is a successful diagnostic, not a
polynomial answer. Twenty invalid-input calls include zero/out-of-field
points, shapes/types, nonprimitive rays, nonsaturated pairs and primitive
non-unimodular triples. One deliberately malformed cap dictionary is
expected to raise before construction and is recorded as such.

Twenty active-cap calls use a fixed eight-term box. The named limits are
bit work, payload, certificate storage, live coefficients, requested or
rounded field degree, integer/intermediate width, term count, jet order,
cache entries, field operations and series products. Several nonzero
small thresholds retain started/completed arithmetic prefixes. These
are fixed thresholds, not thresholds learned from an earlier run. Inactive
inherited `max_requests` or `max_frames` limits are not assumed to stop
this source. Invalid calls and expected caps are included in the 140.

## 2. Exactly 26 large calls

Twenty-four calls are the Cartesian product of exponent widths 2048/4096,
the three bases, two forms and points one/two in the small degree-four
field. For width b the lengths are `(2^(b-1)+1,2^(b-2)+3,2^(b-3)+5)`;
the shift and prefactor are explicitly signed b-bit formulas. The forms
are `(3,0,-2^b)` and `(1,-1,2)`. These test wide integer input/reduction,
not faithful fingerprints of b-bit domains.

Two additional calls use actual acquired field degree 2048 and 4096,
respectively, point one, the identity ray basis, odd lengths
`(2^(D-1)+1,3,5)`, shift `(-2^D+3,1,-1)` and form `(3,0,-2^D)`.
Their box value is directly one by parity; their denominator/normalization
certificates still contain actual D-bit field arithmetic. No huge box is
enumerated. No saved factor, general carry polytope or inverse counter is
used. Every large producer outcome, including a resource exit, is retained
and the next fixed case is still attempted; an independent-audit or
packaging failure stops the remaining phase without a retry.

## 3. Independent arithmetic and prefix replay

The checker reuses only independent arithmetic from the frozen
`check_compact_mask_evaluator.py`: homogeneous-Horner Q construction,
Karatsuba carryless multiplication, polynomial division, extended-Euclid
inversion and coefficient-diagonal jet multiplication. It never calls
the old producer entry point. All such work shares one cumulative audit
ledger per phase; reference fields are cached by degree with acquisition
and lookups charged.

Perturbation coefficients are acquired from generalized integer binomial
coefficients through degree four, including negative exponents. This
differs from the producer's mod-eight powering. Every completed cached
power and inverse is checked; inverse jets are checked by multiplication
with their unit denominators. Numerator/ray jets, scalar exponents,
denominator valuation, normalized term products and final Laurent sums
are replayed. This verifies the compact arithmetic certificates, not
every internal loop iteration of the producer. Literal and geometric
box oracles are separate from those certificate equations.

Completed cache records and terms in a capped prefix are checked without
inventing a final answer. Atomic counters, caps, source fields and
completed/entered operation inequalities are checked. Invalid-input
results retain no final coefficients. A final aggregate present inside
a capped certificate is still a prefix and is not promoted to a result.

## 4. Budgets, bindings and retained failures

The checker reuses the frozen bounded JSON/chunk archive implementation
in `check_root_lift_packets.py`, including its separate failure-writing
budget, integer conversion guard, container preflights and 32 MiB raw
chunks. Its inherited packaging ceilings are declared verbatim; no
global cap dictionary is changed. All imported source dependencies and
both plans are bound before numerical execution. No old experiment is
rerun.

The new phase limits are 200 calls, a cumulative independent reference
budget of 200,000,000 operations and 10^17 selected bit work, at most
20,000 literal points, 512,000,000 reserved audit bits, and 5×10^16
summed producer bit work. Each regular call has the frozen producer
defaults except the declared large bit-work cap 10^16. Wide calls retain
that cap even when an earlier case stops. The bounded archive/metadata
ledger is separate from arithmetic and its own caps are not reset per
case. These are logical ceilings, not process-RAM claims.

Fresh summary, progress, failure and artifact paths are required. Large
execution requires the bound successful 140-call small summary and its
archive hashes. Each full result is archived once. The current acquired
result is also retained in a bounded failure capsule if audit or archive
publication fails. Closing/hash failures retain partial archive paths
and the updated ledger. Final summary serialization is outside the
summary's own pre-write ledger and is reported separately.

A preparation command performs metadata-only roundtrip/rejection checks
after source review. A distinct declaration command binds that record,
sources, recipes, caps and expected counts. Neither may initiate arithmetic.
Small execution, then large execution, each require the parent's separate
authorization. There is no outcome-dependent repair, budget increase,
extra fixture or automatic restart.
