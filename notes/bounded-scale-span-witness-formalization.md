# A bounded set of actual supplying scales preserves the row span

[`BoundedScaleSpanWitness.lean`](../formalization/Wimmelbilder/BoundedScaleSpanWitness.lean)
proves five finite selection and span statements. It starts from actual
labelled rows in a fixed coordinate space, derives a small spanning subset,
and takes its image under the row-to-scale map. No dimension bound for an
abstract span, extracted basis or final span equality is assumed.

## 1. Actual coordinate elimination

Let $R$ be a field, $S$ a finite set of original row labels, and
$v_i\in R^d$ their rows. The source constructs existentially a subset
$S'\subseteq S$ with

$$
 |S'|\le d,
 \qquad
 \mathrm{span}\{v_i:i\in S'\}
 =\mathrm{span}\{v_i:i\in S\}.
$$

The proof is by induction on the actual coordinate count $d$. If every
first coordinate is zero, it selects labels from the remaining coordinates
and lifts their span through the linear map that prepends a zero. Otherwise,
it chooses an original label $p$ with $v_p(0)\ne0$ and eliminates the first
coordinate of every row:

$$
 e_i=v_i-\frac{v_i(0)}{v_p(0)}v_p.
$$

The recursively selected labels still refer to the original rows. Adding
$p$ recovers every eliminated row and then every $v_i$. Thus the selection
contains at most $d$ original labels, even with zero or repeated rows. For
$d=0$, the empty set suffices. The proof uses cached span and coordinate-map
definitions, rather than importing a new finite-dimensional basis library.

## 2. Supplying scales and an arbitrary retained baseline

Let $\sigma:S\to C$ give the scale supplying each row. Set
$C'=\sigma(S')$. The source derives

$$
 |C'|\le |S'|\le d,
 \qquad
 \mathrm{span}\{v_i:i\in S,\ \sigma(i)\in C'\}
 =\mathrm{span}\{v_i:i\in S\}.
$$

Every row at a selected scale is retained, not just the particular selected
rows. For any supplied baseline submodule $B\subseteq R^d$, adjoining $B$
preserves this equality. Consequently, for an actual target vector $t$,

$$
 t\in B+\mathrm{span}\{v_i:i\in S\}
 \quad\Longleftrightarrow\quad
 \exists C'\subseteq\sigma(S),\ |C'|\le d:
 t\in B+\mathrm{span}\{v_i:i\in S,\ \sigma(i)\in C'\}.
$$

The selected set in the stronger span theorem works for all targets
simultaneously. The reverse implication uses actual inclusion of the
restricted rows; it is not a dimension-count inference.

## 3. Endpoint-seed application and its boundary

The ordinary application is
[fixed-template endpoint seed compilation](fixed-template-endpoint-seed-compilation.md).
At a fixed endpoint seed, embed the present atom-pair rows in the common
$D=E_*^2$ ordered coordinate space, padding absent atom labels with zeros.
Use $R=\mathbb F_2$ and let each added diagonal or polar retain its declared
scale label. The result supplies at most $D$ declared scales preserving the
entire added-row span and any fixed baseline.

The application must keep the atom partition, baseline and individual scale
row families unchanged when it restricts the scale list. The selected scales
may depend on the seed. Nevertheless, if some seed works for the full list,
that seed works for one subset of at most $D$ scales. Enumerating all such
subsets, including the empty subset, and applying the ordinary fixed-size
seed compiler therefore finds a successful seed or certifies that no seed
works for that precise full menu. The count of subsets is
$O((m+1)^D)$ for fixed $D$.

That enumeration, integer-lattice projection, generating-function Boolean
operations, polynomial complexity, exact counting and unranking are ordinary
arguments, not checked by this source. In particular, it does not construct
the union generating function for a growing number of scale subsets or
claim uniform sampling from that full union. It proves no useful-seed
existence law, arithmetic progress law or factoring bound.

The theorem concerns coefficient spans. Valid right-hand sides and their
acquisition must still be supplied for a valued readout. It does not grant
unknown target rows as known equations, assume the validity of a conditional
class promise, or remove any cost of acquiring scales, rows or provenance.

## 4. Validation

The final target and unchanged registered umbrella passed in session
`63838`, exit code 0. All five reported statements use only the standard
axioms `propext`, `Classical.choice`, and `Quot.sound`. There were no warnings,
numerical observations or fresh dependency builds. Root owns registration
and the registered umbrella.

Root registered the module and checked the resulting umbrella in session
`36683`, exit code 0. This integration imported the checked target artifacts;
it did not recompile all 187 registered theorem modules or run observations.
