# CentralCandidateCuts: finite scope

Source: [CentralCandidateCuts.lean](../formalization/Wimmelbilder/CentralCandidateCuts.lean).
Ordinary application: [new central cuts](central-candidate-cut-boundaries.md).

The source defines the actual cumulative sum of a supplied sequence of
retained source-cell masses, and the existing cut ranks as these prefix
sums. From the supplied lower bound of two on every retained cell mass,
it derives a gap of at least two between distinct boundaries. It does not
assume the nonadjacency conclusion or a probability bound.

Thirteen statements check:

- cumulative-boundary separation and absence of adjacent boundaries;
- an internal nonboundary rank lies strictly inside an actual block,
  with two positive child masses summing to the original mass;
- a nonadjacent predicate occupies at most the rounded-up half of a
  finite rank range, and its complement occupies at least the rounded-down
  half;
- exact one-third/two-thirds balance, the central pool's nonemptiness,
  its size of at least two for mass at least five, and its offset encoding;
- at least half rounded down of the central offsets are new, the exact
  cardinal inequality $T\le3V$ at mass at least five, and existence of a
  new central rank.

The counts are actual `Finset.filter` cardinalities. These mathematical
finite sets are not a claim that an implementation enumerates the full
candidate interval. The ordinary note supplies the compact forbidden-gap
construction and rank-unrank algorithm.

The module does not acquire the source cells, test divisors, establish the
distinct-semiprime promise, prove a kernel coefficient identity, or claim
that a new cut is useful. The point-cleanup invariant is an explicit
arithmetic obligation. Physical cuts which do not split an odd mask are
not new cuts for this result. No random process, expected runtime or
readable-cut probability is formalized here.

The target-only cached check and current registered umbrella passed in
session `62826` (exit 0), with thirteen reports using only the standard
`propext`, `Classical.choice` and `Quot.sound` axioms where needed. There is
one harmless unused-premise warning: the nonboundary hypothesis itself
excludes rank zero, so the explicit positive-rank hypothesis is redundant.
No fresh dependency build or numerical observation was executed.

Source SHA-256:
`99774594d2b7eb7b556040d9e0890f2089bd217cf087f5d5b9d236feb9daa01a`.
The parent subsequently registered this module and OneHotRefinementTransport.
The integrated 175-module umbrella passed in session `75375` (exit 0),
using the separately checked module objects; no dependency was changed.
