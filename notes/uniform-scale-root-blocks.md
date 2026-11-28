# What a uniformly chosen scaled root block captures

For a fixed rectangle containing exactly one solution edge, precisely one uniform scale produces a root-readable block containing that edge. Its probability is $1/|G|$, even if constructing the block and reading its parity were cheap. This identifies a limitation of uniform scale selection for this particular construction. It does not constrain targeted scales, joint evaluation or other arithmetic relations.

The [Lean module](../formalization/Wimmelbilder/UniformScaleHit.lean) gives the explicit scale/solution equivalence, its cardinality, the total edge-incidence count and rational cardinality ratios. It also connects block membership to eligibility and reuses the checked masked-involution parity theorem. There is no numerical experiment or new evaluator here.

## 1. Exact scale/edge correspondence

Let $G$ be a finite commutative group, let $N\in G$, and let $A,B\subseteq G$. Write

$$
 S=\{(x,y)\in A\times B:xy=N\},\qquad C=|S|.
$$

For $c\in G$, put

$$
 D_c=A\cap c^{-1}B,
 \qquad R_c=D_c\times cD_c\subseteq A\times B.
$$

Fix an edge $(a,b)\in S$. Its membership in $R_c$ is equivalent to the two conditions

$$
 ca\in B,\qquad c^{-1}b\in A.
$$

Their transformed pair $(c^{-1}b,ca)$ has product $ab=N$, so these conditions are also equivalent to $(c^{-1}b,ca)\in S$. The map

$$
 c\longmapsto(c^{-1}b,ca)
$$

is a bijection from eligible scales to $S$. For an edge $(x,y)\in S$, its inverse is $c=ya^{-1}$: the second coordinate is $y$, while $xy=ab$ gives $c^{-1}b=x$.

Consequently there are exactly **$C$ eligible scales for each fixed solution edge**. The equivalence itself needs only $ab=N$ and works without a finiteness assumption; finiteness is needed for its uniform-probability interpretation.

## 2. Expected number of enclosed edges

Let $X_c=|S\cap R_c|$. Counting incidences $(e,c)$ either by edge or by scale gives

$$
 \sum_{c\in G}X_c=C^2,
 \qquad
 \mathbb E_{c\text{ uniform in }G}[X_c]=\frac{C^2}{|G|}.
$$

In Lean, `scaleEdgeIncidencesEquiv` gives an explicit equivalence between the incidence type and $S\times S$; `scale_edge_incidence_card` proves its cardinality $C^2$. The finite-sum/expectation interpretation is the ordinary double-counting argument above. The checked `uniform_scale_incidence_mass` is the corresponding rational cardinality ratio; it does not construct a probability-space object or an algorithm.

No independence between different edges is needed. For general $C$, $C^2/|G|$ is an expected **edge count**, not a probability that the block is nonempty or has odd parity.

When $C=1$, the unique successful scale is $c=ba^{-1}$, and

$$
 \Pr(X_c=1)=\frac1{|G|}.
$$

Independent repeated uniform scales would therefore take $|G|$ draws on average to hit this edge. This statement concerns that fixed sampling rule. It does not assert that every method must draw uniform scales or wait for such a hit. For odd units modulo $2^m$, $|G|=2^{m-1}$, including the one-element case $m=1$.

## 3. What the root readout supplies

The subrectangle has a scaled copy of the same set on its two axes. Its solution-edge parity is

$$
 |S\cap R_c|\bmod2
 =\#\{a\in D_c:a^2=c^{-1}N\}\bmod2.
$$

Indeed, on $D_c$ use the involution $g_c(a)=c^{-1}Na^{-1}$. Edges inside $D_c\times cD_c$ correspond to $a\in D_c$ with $g_c(a)\in D_c$. Its nonfixed pairs cancel in parity; fixed points satisfy $a^2=c^{-1}N$. `scale_root_block_parity` instantiates the earlier checked [scaled-involution theorem](inverse-involution-parity.md).

Reading this parity does not identify or enumerate the individual solution edges. One may remove the entire subrectangle from an indicator expression and account for its parity by the root term; in that geometric sense $X_c$ counts removed edges. With multiple enclosed edges the parity can be zero. Under $C=1$, a successful block has parity one, so there is no such cancellation.

The finite-group proof does not provide a compact representation of $D_c$, efficient membership, root acquisition in an arbitrary group, or efficient subtraction of $R_c$ from the remaining expression. Those costs must be supplied by any implementation. Even when roots modulo powers of two are cheaply lifted, arbitrary scaled interval intersections need their own acquisition bound.

## 4. Formal scope and proof checks

`UniformScaleHit.lean` proves nine named definitions/theorems reported by `#print axioms`: the explicit eligible-scale and incidence equivalences, their cardinalities, three rational mass identities, actual block membership and masked root parity. The equivalences use finite sets only for the block/parity specialization; the algebraic correspondence is stated for arbitrary subsets. The probability identities assume a finite group.

The module is registered after `LiftOrbitReadout` as module 116. Its target and the registered umbrella are checked against the repository's pinned Lean 4.35.0 and mathlib dependencies, without a dependency build or numerical call. An initial elaboration exposed a missing rational-field import; replacing the weaker rational-definitions import supplies the cast/power identity. No mathematical statement was weakened.

This result advises against using a new uniform-scale pool as the sole proposed improvement on one-edge prefix queries. A targeted scale source, a relation which acts on many retained queries together, or an evaluator that resolves those queries directly remains a different route. The theorem supplies neither a general factoring lower bound nor an expected polynomial upper bound.
