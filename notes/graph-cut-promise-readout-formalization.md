# Graph cuts, one promise, and a compact readout dual

[GraphCutPromiseReadout.lean](../formalization/Wimmelbilder/GraphCutPromiseReadout.lean)
formalizes the finite graph core of
[the actual prefix-baseline criterion](prefix-baseline-cycle-criterion.md).
Target check session **92713** passed the module and the existing
registered umbrella with the pinned Lean 4.35.0 binary and cached
dependencies. All thirteen axiom reports use only standard axioms
(`propext`, `Classical.choice`, `Quot.sound`, or a subset), with no
`sorryAx`. There was no fresh dependency build. Registered umbrella
integration passed session **16509**, importing all 172 proof modules.
There are no numerical producer or reference calls.

The graph is supplied by finite edge endpoints $s,t:E\to V$. A genuine
walk is an inductive sequence of edges, each accompanied by its actual
forward or reversed endpoint equalities. The module defines its binary
weight sum and its edge chain, and proves their finite-sum pairing
identity. No cycle-space basis is assumed.

Supply a root $r(v)$ and a genuine walk from $r(v)$ to every vertex $v$,
with $r(s(e))=r(t(e))$ on each edge. Such walks are ordinarily obtained
from a spanning forest. For an edge weighting $w$, let $\phi_w(v)$ be its
sum along the supplied root path and define

$$
 \sigma(w)_e=w_e+\phi_w(s(e))+\phi_w(t(e)).
$$

The checked walk-telescoping theorem gives

$$
 \sum_{e\text{ along a walk }u\leadsto v}
       (\phi(s(e))+\phi(t(e)))=\phi(u)+\phi(v).
$$

Consequently $\sigma$ kills every cut. Conversely, if $\sigma(w)=0$,
the explicitly constructed path potential satisfies
$w_e=\phi_w(s(e))+\phi_w(t(e))$. This proves the exact cut-space test
from the path data, rather than taking the test as a hypothesis.

For one additional promise weighting $p$, the module proves

$$
 w\in\{\text{cuts}\}+\mathrm{span}\{p\}
 \quad\Longleftrightarrow\quad
 \sigma(w)=0\ \text{or}\ \sigma(w)=\sigma(p).
$$

The source states the left side as the two explicit coefficient
representations $w=d\phi$ or $w=d\phi+p$. This is exactly the binary
row span. A separate finite-sum theorem identifies $d\phi$ with the
weighted sum of the actual vertex incidence rows. Thus the representation
retains its scalar readout from the supplied marginal values, adding the
promise value in the second case.

For every edge $e$, the source constructs the actual chain

$$
 C_e=\mathrm{chain}(r(s(e))\leadsto s(e))
       +[e]+\mathrm{chain}(r(t(e))\leadsto t(e)).
$$

Its pairing with $w$ is $\sigma(w)_e$, and it annihilates every cut.
If both readable signatures fail, the proof produces either $C_e$ or
$C_e+C_f$ whose pairing with the promise is zero and whose pairing with
the target is one. The construction derives the two required edge
indices from the failed signatures. It does not assume a separating
functional. With actual forest paths these chains are the usual
fundamental cycles, with a zero chain for a tree edge.

Thirteen theorems check walk additivity, the zero walk evaluation, walk
telescoping, chain pairing, signature additivity, cut annihilation, exact
cut membership, the one-promise criterion, cycle-chain pairing, the
one-or-two-chain dual, incidence-row synthesis, marginal readout and
promise-corrected readout.

The ordinary application must acquire the full partition, refine public
points into singleton atoms where needed, and substitute known diagonal,
point-star and range-zero edge values with their exact constants. It
then forms the remaining unknown-edge graph and the corrected marginal,
promise and query coefficients. Those arithmetic constructions, the
nonwrapping prefix reduction, and the existence of a consistent actual
kernel assignment are not supplied by this graph proof.

Likewise, the source does not construct a spanning forest, bound the
lengths of its paths, or prove an algorithmic work bound. These are the
ordinary finite-graph operations that make the displayed dual compact:
simple forest paths have at most $|V|-1$ edges, so two path cycles use
$O(|V|)$ edge incidences before cancellation. The theorem permits arbitrary
genuine root walks; its algebra does not depend on their optimality.

The one-or-two-cycle conclusion is specific to the baseline with **one**
extra promise row. Additional alignment or other valued rows must also
annihilate a proposed dual before it certifies non-readability for that
larger menu. A surviving dual gives another formal edge assignment with
the same acquired values, not necessarily another inverse graph, and
proves no lower bound for factorization or expected acquisition cost.
