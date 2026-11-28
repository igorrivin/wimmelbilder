# HubTriangleReadout: actual cycle and candidate obstruction

Source: [HubTriangleReadout.lean](../formalization/Wimmelbilder/HubTriangleReadout.lean).
Arithmetic application: [outer-hub triangle obstruction](outer-hub-triangle-obstruction.md).

The module first derives hub fixation from actual finite cardinality.
A supplied set $H$ has more than half the finite physical domain, and an
actual permutation preserves its cardinality. The proof constructs a point
of $H\cap\beta H$ by the finite pigeonhole inequality. If every point of
$H$ has the hub atom label, and component labels respect every actual
permutation edge, this overlap gives equality of the hub's left and right
component labels. Neither overlap nor fixation is assumed as a premise.

A `HubTriangle` then records three actual graph edges and their endpoint
equalities, allowing either stored orientation. Its chain is constructed
as the chain of a genuine closed `IncidenceWalk`, rather than supplied
as an abstract vector with the desired pairings. The checked walk identities
derive cancellation against every cut and vertex incidence row.

For an arbitrary protected index set $T$, a label map $\ell:T\to I$
selects original target labels. The target hypotheses are the concrete
three-edge membership statements:

$$
 w_j(e_{st,i})=[j=\ell(i)],\qquad
 w_j(e_{th,i})=w_j(e_{hs,i})=0.
$$

From them the module derives the triangle's actual one-hot signature,
its pairing with every finite target combination, and its value one on
the promise row $\sum_jw_j$. The index set $T$ can describe just a
protected subset; no triangle is required for every original label.

Fixation of the three vertices at every supplied component scale forces
each actual component diagonal and polar, and their full combined span,
to vanish on the triangle. Adding two triangle chains consequently gives
a homogeneous dual for all cuts, the single promise and the entire
alignment family, with target signature
$\mathbf e_{\ell(i)}+\mathbf e_{\ell(j)}$.

The last statements use actual finite target rows and the existing
`oneHotCandidates` definition. Whenever a target combination is represented
by cuts, a scalar multiple of the promise and the alternating coefficients
of an alignment-span row, its coefficients agree on all protected labels.
Thus all such valued relation tests give exactly the same candidate
signature on those labels. If a protected label's actual one-hot vector
satisfies the supplied observations, every protected label survives.
The theorem does not assume that the target values are already known or
that the constructed dual is a second inverse permutation.

Fourteen statements cover the majority argument; three-edge pairing,
cut/incidence cancellation and zero-row pairing; fixation-derived full
alignment annihilation; target, combination and promise signatures; the
paired homogeneous dual; equal readable coefficients; candidate
indistinguishability and retention under a feasible protected label.

## Arithmetic boundary

The source does not prove the outer interval formula, its product-range
width, the safe source/window geometry, or the existence of a suitable
nonsingleton target witness. Those ordinary arguments establish the actual
unknown graph edges and three-edge target memberships. The majority
application requires the strict inequality, so the arithmetic exception
$N=K-1$ cannot be dropped. Completeness and acquisition of component labels,
known-entry scalar corrections, coefficient certificates and all costs
remain separate obligations.

The coefficient theorem applies to the named cuts-plus-one-promise-plus-
alignment menu after known entries have been substituted. Additional
valued rows need their own annihilation proof. Intersecting a previously
retained exclusion filter preserves the protected class only for labels
not excluded by that filter. A lower bound on retained protected mass
also requires that the true factor label belong to that class; otherwise
the whole class may be excluded. No general failure or factorization
lower bound is asserted.

The target-only cached check and current registered umbrella passed in
session `87922` (exit 0), with fourteen reports using only the standard
`propext`, `Classical.choice` and `Quot.sound` axioms and no warnings.
No fresh dependency build or numerical observation was executed.

Source SHA-256:
`588c3f6157d32b359580fd3d43010e7e3fc01ab0a1a956084be4b51b0647d900`.
The parent subsequently registered this module. The integrated 177-module
umbrella passed in session `32610` (exit 0), using the separately checked
module objects. No frozen source, checker, declaration or result changed.
