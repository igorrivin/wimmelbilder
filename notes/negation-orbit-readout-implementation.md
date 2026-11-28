# Negation-augmented sparse readout implementation

[negation_orbit_readout.py](../code/negation_orbit_readout.py) implements the
exact finite menu in
[negation-orbit-sparse-readout.md](negation-orbit-sparse-readout.md). It
inherits the frozen baseline's validation, metering, input compilation,
coefficient overlays, product tests and final output handling. It overrides
only grid acquisition, signed-root acquisition, reflected-pair processing
and result metadata. It does not mutate the baseline module or its globals.

The interface is

```python
readout_negation_orbits(N, records, output_count, caps=None)
```

Records retain exactly the five baseline fields: `bits`, `N`,
`incoming_indices`, `target_indices`, and positive `outputs`. Numerators
must be coherent base or opposite lifts of the one supplied odd `N`.
Masks are canonical odd-index interval unions. Output bit vectors preserve
separate requested queries throughout.

This note describes reviewed source, not a numerical outcome. No new origin,
dyadic decomposition, arbitrary alignment, singleton inverse rule, factor
test or source-specific promise is added to the menu.

## 1. Shared grids and two root towers

At each width, cuts come from inputs at that width and projections of the
already acquired higher grid. They are closed under the half-turn and
negation. In odd-index coordinates of period $P$, negation sends an endpoint
$e$ to $P-e$; the producer uses its cyclic residue and retains both domain
endpoints. Lower-width inputs never refine a higher grid. Ordered lower-half
cells are reflected by the shared index map $i\mapsto r-1-i$.

The baseline's lower-range links are retained. A projected upper rectangle
therefore denotes its **entire** range on the refined lower grid, even when
it contains many lower cells. Four-corner coefficient updates perform each
transfer without expanding an independent symbolic expression per cell.

Two ascending root towers are acquired for $N$ and $-N$. At a width, each
tower classifies the two lifts of every preceding base root into the base
or opposite target. Both lifts have the same square modulo the new modulus.
The width-one root is handled directly. Each stored width contains:

* `roots_base`, `roots_other`, for $N$ and its opposite lift;
* `roots_negative_base`, `roots_negative_other`, for $-N$ and its opposite
  lift $H-N$.

All four arrays commit atomically at a width. A cap during the second
signed tower leaves no half-committed root width. `root_levels` counts
committed widths; `signed_root_levels` counts completed signed towers and
can include paid work from an uncommitted width. Root candidate and square
counters retain all actual attempted work.

## 2. Canonical reflected-pair processing

The producer processes each ordinary diagonal separately, using its
positive root parities. If a diagonal cell is individually fixed by
reflection, it also acquires the negative-root parities and checks their
required agreement. This includes width two.

For a distinct lower-half pair $(i,j)$, its reflected ordered pair is
$(r-1-j,r-1-i)$. The lexicographically earlier pair owns the orbit. A
self-reflected pair is evaluated by roots: its phase-zero coefficient uses
`roots_negative_other` and its phase-one coefficient uses
`roots_negative_base`. These are the targets $H-N$ and $-N$, respectively.

A two-member orbit gathers both members' phase vectors into $\alpha,\beta$.
It tests both product spans and ORs their exclusions separately by phase.
The combined cases are:

| Exclusions | Acquired contribution |
|---|---|
| Neither phase excluded | $(\alpha+\beta)z+\beta L$ |
| Phase zero excluded | $\beta L$ |
| Phase one excluded | $\alpha L$ |
| Both phases excluded | Zero |

Here $z$ is the actual base-phase query on the canonical pair and $L$ is
one full refined lower rectangle. The equality of the two possible lower
rectangles follows from the completed lower negation menu. Thus the
producer sends one canonical rectangle, not two copies.

For the both-zero case, the certificate distinguishes a member that
excludes both phases from opposite exclusions contributed by different
members. In the latter case it computes and checks that the two odd-cell
diameters sum to at most two. The proof then reduces to at most two lower
cells and their product or reflected-product exclusions. It does not impose
a new unproved lower relation. The proof note also establishes that all
self-reflected root constants agree with the lower equations after arbitrary
grid refinement.

Each unexcluded two-member orbit receives exactly one formal parameter,
even if its requested output coefficient vanishes. This is a bijective
parameterization of the specified augmented menu. It is not a claim that
all formal assignments arise from arithmetic inverse permutations.

## 3. Certificate and output contract

The overall certificate shape matches the baseline: shared `widths`,
compiled `inputs`, and descending committed `levels`. Numerator `N`, cuts,
roots and coefficient tables are shared instead of copied into every query.
Each level retains its two full coefficient tables and local orbit records.

An orbit adds `members`, `coefficients_by_member`, and
`excluded_by_member` to the combined phase coefficients and exclusions.
It records its rule, root parities, any individually fixed diagonal check,
the lower-zero certificate, constant delta, lower coefficient and optional
free parameter. The kinds are `diagonal`, `reflected_roots`, `both_zero`,
`a_zero`, `b_zero`, and `free`.

Free-query records retain the compact baseline shape
`{bits, i, j, outputs, free_id}`. They reference canonical lower-half cells
in the shared width table and mean actual base-phase inverse queries.
The final expression is the constant output vector plus those queries with
their separate output coefficients. A requested coordinate is determined
exactly when no free coefficient contains it. An unresolved witness names a
formal parameter whose toggle changes that coordinate.

A complete acquisition can therefore still report unresolved parities.
Original caller-owned roots and constants remain separate and must be
added by an explicitly charged caller stage before a whole original query
is declared determined.

## 4. Work, storage and cap semantics

Let $G$ be the total number of cells in the common two-dimensional grids,
$J$ the supplied interval-pair count, $m$ the maximum width and $q$ the
output count. Reflection doubles the baseline's possible axis cut count,
so its geometric envelope is four times the corresponding cell count.
It does not enumerate the residue domain. Local orbit processing visits
$O(G)$ pairs and emits $O(G+J)$ rectangle updates. The conservative bound is

$$
 \widetilde O\bigl((G+J+1)(m+q+1)^2+m^4\bigr)
$$

bit work, plus reading unreduced input integers, with polynomial shared
certificate storage as in the proof note. No dense Gaussian elimination is
performed by the producer. The original augmented matrix belongs to the
independent small checker.

The default cap names and values are unchanged from the frozen baseline;
they are exported as metadata. Caller overrides are explicit parameters.
The new work counters separately expose reflection pair merges,
self-reflected root pairs, opposite-exclusion cases and signed root levels.
All coefficient-vector operations, cut generation/sorting, root arithmetic,
product tests, certificate storage and temporary tables are charged.

Grid and root prefixes are committed independently. A readout level is
committed only after its whole overlay, classification and outgoing
coefficient list are consistent. An exit at any resource cap returns the
committed certificate prefix, stage, active event and paid-work ledger,
but omits final constants, free expressions, determination masks and parity
answers. Uncommitted allocations or operations can appear in the attempted
work counters. Logical reservations are not a physical Python RAM bound;
source loading, extraction and serialization belong to separately charged
caller/checker stages.

## 5. Immutable dependency and verification boundary

The imported baseline source is
[lift_orbit_readout.py](../code/lift_orbit_readout.py), SHA-256
`47fa9473e8e11a176f4a126e44de9f77bb5325d7493f7f81b415b9f0fa1830b6`.
The new module records that dependency explicitly; experimental declarations
must bind both files. No old source was edited.

The implementation has passed syntax checking and independent static
reviews of the arithmetic, small-width conventions, reflection orbit
aggregation, lower transfers and resource-prefix behavior. Numerical
controls require a separately frozen declaration and checker. The planned
small checker assembles the **original augmented equations** independently
and compares their exact span and literal inverse values; large saved
inputs require sparse certificate replay plus all original caller roots
and constants. Neither form of checking establishes a general factoring
success law.
