# Active cubic columns and early verified divisor readout

The retained-quadratic worklist can avoid allocating cubic monomials that
never occur, and can check a small factor projection before exhausting its
queue. These changes preserve a precise completed-space statement and a
pathwise readout implication. They do not imply that all capped runs have
the same success probability, or supply a general multiplication
completeness theorem.

[EarlyQuadraticReadout.lean](../formalization/Wimmelbilder/EarlyQuadraticReadout.lean)
checks the abstract linear low-intersection identity and a monitored-state
readout theorem. The Boolean-column interpretation, implementation and
bit-cost analysis remain ordinary proofs.

## 1. Append-only active cubic columns

Install every squarefree degree-at-most-two monomial initially, in a fixed
degree order. Whenever construction of a source product encounters a new
cubic monomial, append a column for that exact support. Never rename old
columns or alter an old stored row. All appended columns have degree three,
so every cubic column stays above every low column. Within the cubic block,
arrival order may differ from the full-universe monomial order.

At any time, zero extension gives an injective linear map from active
coefficient vectors to the full \(F_3\) universe. Existing absent columns
have coefficient zero. Every source product must discover its actual
cubic supports before encoding; discarding an unseen term would be an
unsound truncation. A column appended for a term that later cancels is
harmless, though its allocation and index remain charged.

Addition and Boolean multiplication by a variable, when applied to a
queued low row, commute with this full-space interpretation. Thus every
stored row and every insertion is the same mathematical operation in
\(F_3\). The active image of the low intersection is exactly
\[
 \operatorname{image}(S\cap F_2^{\rm active})
       =\operatorname{image}(S)\cap F_2.                   \tag{1}
\]
All low columns were installed initially, and no high column is identified
with a low one. The generic linear-map identity in (1) is checked as
`active_columns_low_intersection`, under its explicit inverse-image
hypothesis; injectivity gives the separately checked exact equality test.

At queue exhaustion every variable product of every low basis row has
been inserted, including any columns it introduced. The same terminal
and leastness proof from the
[incremental note](incremental-quadratic-saturation.md) applies in the
full universe. Therefore the completed low space is exactly the same
least \(L\)-stable space as with preallocated cubic columns. Neither
support compression nor the changed within-cubic pivot order strengthens
that space. They may change arithmetic work and partial output at a cap.

Hashes and replay certificates must record their coordinate convention.
For example, a row hashed at its birth width remains the same row after
later zero columns are appended; a verifier must use that recorded width
or a separately declared canonical encoding, rather than silently changing
the hash convention.

## 2. Charged active-width bounds

Let \(A_{\max}\le C_3\) be the largest active column count, with
\(C_2\) low columns present from the start. The number of queued low rows
is still at most \(C_2\), independent of the active cubic count. With
\(I\) supplied rows, there are at most \(I+VC_2\) source insertions.
Elementary coefficient elimination consequently costs at most
\[
                  O((I+VC_2)A_{\max}^2).                 \tag{2}
\]
This is a coefficient-bit bound. Product construction, support discovery,
column maps, row/proof metadata, hashes and output writing are additional
charged work. An implementation must use an explicit lookup model rather
than assume an unbounded dictionary is a unit-cost oracle. Deterministic
indexed or sorted finite tables suffice for a polynomial bound.

The coefficient table needs at most \(O(A_{\max}^2)\) bits. Increasing
column widths, pending products and immutable parent-row certificates must
also fit the actual storage policy. Low-column allocation alone can be
large. Setting \(A_{\max}=C_3\) recovers the conservative polynomial bound
from the full-universe analysis; no small-active-support theorem on
arbitrary multiplication inputs is assumed.

## 3. What early readout preserves

Let the observed state be the affine cover implied by all affine rows
currently retained by one fixed continued worklist execution. Distinct
leading pivots imply that this cover changes only when a new affine pivot
is inserted; changes to quadratic or cubic rows without an affine pivot
do not silently alter its affine intersection.

Run the same public projected divisor check once after initial setup, and
after each new nonconstant affine pivot. Check every candidate when the
projected rank is at most four (at most 16 candidates); otherwise return
inconclusive. A constant-one pivot certifies contradiction and terminates
that class without an additional projected readout. There are at most
\(V\) nonconstant affine pivots, hence at most \(V+1\) readout calls.
Without the contradiction shortcut, baseline plus every affine pivot
would instead allow \(V+2\) calls.

Every observed affine cover at any time equals the cover at its most recent
monitored time. In particular, if a final projected readout on the continued
trajectory would find a checked factor, the same readout was available at
one of these earlier calls. Stopping immediately on that checked factor
therefore preserves this useful event. The checked theorem
`early_readout_preserves_terminal_event` formalizes that implication for
an arbitrary observed-state predicate; it assumes the monitoring premise,
not an implementation of affine elimination or divisor checking.

This comparison concerns the same fixed continued algebraic trajectory,
with readouts not changing its inference choices. Extra projection work
can hit a shared cap sooner. Active-column order can change the partial
matrix trajectory. Therefore no domination of another capped algorithm's
success probability is inferred. Current and prior resource outcomes
must remain separately recorded.

Suppose the acquired chart expresses \(T\) original wires in \(V\)
parameters and has \(\alpha\) observed factor bits. Dense elimination and
composition admit a conservative per-call polynomial bound, for example
\(O(V^3+TV^2+V\alpha^2)\) coefficient-bit work, plus index handling and
at most 16 division/original-circuit verification calls. High-rank exits
still pay for the projection. Charge up to \(V+1\) such calls, all source
acquisition and every matrix operation performed before stopping. An early
success does not justify retrospectively deleting already performed work.

## 4. The conditional expected-cost theorem includes the public class

Fix a promised distinct odd semiprime \(N\), of bit length \(n\). A
complete public trial samples a factor-length class and a presentation,
constructs its original circuit and chart, runs the declared inference and
readout schedule, and verifies any returned divisor. Neither the class nor
the presentation receives hidden factors. Its cost includes all rejection,
construction, inherited preprocessing, matrix work and readout calls.

For independent repetitions of the same complete trial, with success
probability \(s_N>0\) and mean bit cost \(\mu_N\), expected total work
is \(\mu_N/s_N\).
Cost and success within a trial need not be independent. More generally,
if after every reached unsuccessful history the next complete trial has
conditional success at least \(s\) and conditional expected cost at most
\(\mu\), summing cost over trial-start events gives an upper bound
\(\mu/s\). These must be bounds on the fixed input and actual history,
not averages over inputs or only completed resource outcomes.

A sufficient acquisition hypothesis is that one public factor-containing
class has a useful-presentation probability at least \(\rho\), with a
uniform polynomial complete-trial cost bound. Uniform selection from
\(J(n)=O(n)\) public length classes then gives success at least
\(\rho/J(n)\), and expected work at most \(J(n)\mu/\rho\).
The joint useful event includes both the correct class and a presentation
whose reached projection permits a checked divisor. Empty classes with
small rank are not successes.

For a completed worklist on a polynomial-size circuit, its worst-case
algebraic work is polynomial by the preceding finite bounds, even when
that polynomial is numerically very large. What is missing is a uniform
useful-rank or progress theorem for the arithmetic family. Early readout
and active columns improve acquisition costs on particular trajectories;
their correctness does not supply that theorem.

## 5. The next structural question

The first-factor affine image need only have rank $O(\log n)$ for a
polynomial candidate readout. Exact rank zero or one is a stronger target.
The separate [boundary-moment and flatness note](boundary-moments-and-flatness.md)
gives a precise dual extension statement, a public spurious-boundary
witness, and a sufficient flatness theorem with both directions of the
solution correspondence. Those are ordinary algebraic proofs, not claims
that the current Lean module formalizes them or that multiplication
satisfies their premises uniformly.

A spurious normalized functional refutes only exact boundary completeness
of the tested fixed-point space; it need not refute useful logarithmic
rank or polynomial expected work. Conversely, successful small projected
readouts do not establish a general extension theorem. Actual source and
presentation acquisition, or arithmetic structure forcing a useful rank,
remains the primary proof target.
