# Shared private roots and the actual quotient-row readout

Quotient rows may share private roots, but their useful relation space
must be measured at the original roots. This note acquires that space
exactly from the shared atom-relation kernel. It gives a sharper pooled
stopping test, and a spanning-forest implementation for all quotients
of already acquired vertex representations. Neither construction proves
a better rate of acquiring the original arithmetic relations or a new
complete factoring bound.

The arithmetic interfaces are the
[shared-atom relation readout](s-unit-relation-readout.md) and
[exact outside-support kernel](gcd-free-ideal-refinement.md).
The source comparison in §5 uses the actual private-shape construction
in §5.1 of the [reviewed multilevel manuscript](https://crypto.sjtu.edu.cn/factoring.pdf).
All statements here are ordinary mathematics; no new formalization is
claimed.

## 1. Seed roots, public rows and exact readout

Let $N$ be odd and have at least two distinct prime divisors, as after
the source's primality and perfect-power preprocessing. Draw independent
uniform units $h_1,\ldots,h_s$ modulo $N$, and expose only
$\sigma_v=h_v^2$. A failed unit test may return a verified proper
factor immediately. Conditional on the exposed squares, the private
roots are independent uniform points in their respective root fibers.
Those fibers are cosets of

$$
                 K_N=\{z\in(\mathbb Z/N\mathbb Z)^\times:z^2=1\}.
$$

The proof uses $|K_N|=2^{\omega(N)}\ge4$; the algorithm does not
need to know $\omega(N)$ or factor $N$ to construct this group.
Uniform seeds are acquired by the source's finite-bit interval sampling
and gcd tests; under its rough-input preprocessing the unit acceptance
probability has the same constant lower bound as before. These draws
and all modular inverses remain charged.

Let $B\in\mathbb Z^{s\times m}$ be a public exponent matrix. A
row index $i$ has public square and saved, possibly shared private root

$$
 R_i=\prod_v\sigma_v^{B_{vi}},\qquad
 p_i=\prod_vh_v^{B_{vi}},\qquad p_i^2=R_i.
$$

For quotient rows indexed by oriented graph edges $i=(u,v)$, the
column of $B$ is the signed incidence vector with $+1$ at $u$ and
$-1$ at $v$. The general exponent notation also permits public products
of such rows. Negative exponents use verified modular units.

Suppose the actual public arithmetic acquisition supplies row elements
$g_i=A(C_i)$ in the explicitly presented product algebra, where
$A:\mathbb Z^a\to E^\times$ is the original atom map and
$C\in\mathbb Z^{a\times m}$ is its saved exponent matrix. The
localized atom evaluations give the actual identity $g_i\mapsto R_i$.
No homomorphism on arbitrary rational elements of the whole algebra is
assumed. Only the original atoms and their verified unit denominators
are evaluated, as in the shared-atom readout.

Acquire the full integer relation lattice

$$
 \mathcal L=\{e\in\mathbb Z^m:A(Ce)=1\}
   =\mathrm{pr}_e\ker_{\mathbb Z}[\,C\mid-R_A\,],
$$

where $R_A$ generates the acquired atom kernel. The polynomial
integer-kernel and projection construction is precisely the one
already justified in the shared-atom note. It charges the full atom,
field and binary-matrix descriptions; it never expands powers with
large numerical exponents.

For an actual $e\in\mathcal L$, write coordinatewise
$e=\epsilon+2w$ with $\epsilon_i\in\{0,1\}$, including for
negative $e_i$. Compute

$$
        Y=\prod_iR_i^{-w_i},\qquad X=\prod_ip_i^{\epsilon_i}.
$$

Then $X^2=Y^2$ and, more precisely,

$$
                         XY^{-1}=\prod_vh_v^{(Be)_v}.
$$

The first equality follows from $\prod_iR_i^{e_i}=1$; the second
uses $B\epsilon+2Bw=Be$. Thus the relevant parity is
$Be\bmod2$, not merely $e\bmod2$.

All choices before readout must depend only on the exposed squares and
independent public coins. This includes edge selection, failed point
searches, field selection, valuation refinement and integer-kernel
computation. Conditional on that entire public transcript, if
$Be\not\equiv0\pmod2$, the ratio $XY^{-1}$ is uniform in $K_N$.
One seed with odd exponent already supplies this uniform factor after
conditioning on the others. The two values $1,-1$ are the only ones
that fail to give a proper factor from the two gcds. Therefore

$$
 \Pr(\text{proper factor from this relation}\mid\text{public transcript})
             =1-2/|K_N|\ge1/2.
$$

There are two distinct zero-parity cases. If $Be=0$ over the integers,
then $X=Y$ identically. If $Be=2t\ne0$, then
$XY^{-1}=\prod_v\sigma_v^{t_v}$ is public. It may happen to be a
useful order-two residue, but no fresh-root success probability follows.
Thus zero seed parity does not prohibit every possible factoring exit;
it removes this particular private-root guarantee.

## 2. Acquire all seed-visible relations and use independent tests

For an integer generating matrix $R_{\mathcal L}$ of the full relation
lattice, compute

$$
          r_{\rm vis}=\mathrm{rank}_{\mathbb F_2}
                          (B R_{\mathcal L}\bmod2).
$$

Column elimination selects actual relation generators
$e_1,\ldots,e_{r_{\rm vis}}$ whose seed-parity vectors are independent.
This is an exact test: there is a relation with nonzero seed parity if
and only if $r_{\rm vis}>0$. Scanning an arbitrary odd row relation
would not be sufficient. The computation and the ensuing modular
exponentiations are polynomial in the acquired descriptions and binary
exponent lengths.

The selected ratios $X_jY_j^{-1}$ are jointly independent uniform
points of $K_N$, conditional on the pre-readout public transcript.
Indeed choose one reference root for each exposed square, solely in
the proof, and write $h_v=\bar h_v k_v$ with independent uniform
$k_v\in K_N$. A rank-$r_{\rm vis}$ binary matrix defines a surjection
$K_N^s\to K_N^{r_{\rm vis}}$. Every fiber has the same size.
The fixed reference-root factors merely translate its uniform image.
Consequently testing the independent visible relations gives

$$
       \Pr(\text{all tests fail}\mid\text{public transcript})
                      =(2/|K_N|)^{r_{\rm vis}}\le2^{-r_{\rm vis}}.
$$

This also supplies the history guard when reusing seed roots after a
failed readout. The failure values impose affine constraints on the
already tested seed-parity forms. A new form outside their binary span
still has uniform image in $K_N$ conditional on those constraints.
One must charge and track that span. Arbitrarily repeating dependent
parity tests does not produce additional independent attempts.
Here subsequent choices may use the exposed squares, public coins and
previous tested ratios or failure values. They must not add a filter
depending on an untested private-root function or its running time.
Alternatively restart with fresh seeds after a failed block.

This improves the use of an acquired relation block, not its arithmetic
acquisition rate. In particular $m^2$ quotient rows do not supply
$m^2$ independent private roots.

## 3. The correct pooled stopping quantity

Fix the public fields, terminal support and seed system. Include
rational outside-support valuations if the rational row corrections
are not already supported on the terminal rational base. Let $V$ be
the acquired exact outside-support matrix on the atoms, and compute an
integer basis $Q$ of

$$
                  \mathcal K_S=\ker_{\mathbb Z}(VC).
$$

This kernel is saturated in $\mathbb Z^m$: its quotient embeds in a
free abelian group. In particular its reduction modulo two has dimension
$\mathrm{rank}\mathcal K_S$, and the reduction map identifies
$\mathcal K_S/2\mathcal K_S$ with that image. Define the acquired
seed-visible defect

$$
                 \eta=\mathrm{rank}_{\mathbb F_2}(BQ\bmod2).
$$

Let $H_S$ be the subgroup generated by $A(C\mathcal K_S)$. Its
elements are actual S-units, even when the original individual rows
are unfinished. The public bound from the S-unit note gives

$$
                  \dim_{\mathbb F_2}(H_S/H_S^2)
                              \le t_*:=r_*+J+1.
$$

The exact relation lattice satisfies $\mathcal L\subseteq\mathcal K_S$.
The kernel of the surjection
$\mathcal K_S/2\mathcal K_S\to H_S/H_S^2$ is precisely
$(\mathcal L+2\mathcal K_S)/2\mathcal K_S$. To check the nontrivial
inclusion, if $A(Cu)$ is a square in $H_S$, choose a preimage
$v\in\mathcal K_S$ of its square root; then $u-2v\in\mathcal L$.
This does not assume that an arbitrary square root in the ambient
number field lies in the generated subgroup.

Applying the seed map to this kernel loses at most $t_*$ dimensions.
More explicitly, for any linear map $b:F\to G$ and subspace
$L\subseteq F$, the quotient $b(F)/b(L)$ is an image of $F/L$.
Therefore

$$
                      r_{\rm vis}\ge\eta-t_*.
$$

Thus $\eta>r_*+J+1$ forces an acquired relation with the private-root
guarantee, and a surplus of $r$ forces at least $r$ independent visible
tests. The exact atom-kernel algorithm can succeed before this
sufficient bound is met.

For independent original rows $B=I$, this recovers the published
$\nu=m-\mathrm{rank}_{\mathbb Q}(VC)$ criterion. For graph
quotients, $\eta\le\mathrm{rank}_{\mathbb F_2}B=s-c$, where
$c$ is the number of connected components, including isolated vertices.
Cycle directions can make $\nu$ large without increasing $\eta$.

Appending one actual public row, with fixed seeds, fields and support,
increases $\eta$ by zero or one. The old integer kernel embeds by a
zero last coordinate. The quotient of the new kernel by the old one
is isomorphic to the subgroup of $\mathbb Z$ consisting of its last
coordinates, so it is free of rank at most one. Its basis can extend
the old basis, proving the claimed binary image increment. Re-exposing
ideal factors changes the presentation but not this actual kernel.
Adding a new seed with zero entries on all old columns likewise does
not change the old image.

This is a measurable progress quantity, not a drift theorem. Artificial
products of previous rows must retain their actual seed-incidence
columns; assigning new identity columns would invent private randomness.

## 4. All quotients of acquired vertex representations need only a forest

There is a useful exact compression when each exposed square already
has an acquired public atom representation. Write its atom column as
$D_v$ and its algebra element as $a_v=A(D_v)$, with $a_v\mapsto
\sigma_v$. If edge representations are obtained by taking their
quotients, rather than by independent new arithmetic searches, then

$$
                       C=D B_{\mathbb Z},
$$

where $B_{\mathbb Z}$ is the oriented graph incidence matrix. For the
edge relation lattice, the full attainable integer seed-exponent set is

$$
 B_{\mathbb Z}\mathcal L_{\mathrm{edge}}
       =\ker(A\circ D)\ \cap\ \mathrm{im}_{\mathbb Z}B_{\mathbb Z}.
$$

Both inclusions follow directly: an edge relation has zero atom
product, and every vector in the intersection has an integer edge
preimage which is then a relation. The integer incidence image consists
exactly of vectors whose coordinates sum to zero on every connected
component. It is saturated and is already the incidence image of any
spanning forest with the same components.

The converse has an explicit small lift. Orient each forest edge from
child to parent. For a vector $u$ with component sums zero, put on the
edge from a nonroot vertex $v$ to its parent the sum of $u$ over the
subtree at $v$. The resulting incidence vector is $u$, including at
the root. These additions increase bit length by at most
$\lceil\log_2s\rceil$; no search through edge subsets is needed.

Accordingly, acquire the vertex relation lattice once, intersect it
over the integers with the component-sum constraints, and lift its
generators through the forest. This acquires exactly every attainable
seed parity of the complete quotient family, with polynomial work in
the vertex/atom descriptions and the component specification. It need
not materialize a quadratic list of quotient rows. One may perform the
same operation on the outside-support kernel before the exact relation
step.
For an arbitrary explicitly supplied graph, reading its edges and
finding a spanning forest is additional work linear in that edge list.
For all quotients within prescribed components, the components and a
forest have a direct description of size linear in the vertex count.

Adding chords inside these components cannot improve $\eta$ or the
set of exact visible relations in this reuse regime. This conclusion
does not cover separately acquired edge decompositions: those can
have different algebraic columns even when their modular values are
the same quotients. Any gain from those columns must pay their actual
arithmetic acquisition.

The [checked star-compression core](quotient-star-compression-formalization.md)
proves the literal integer incidence, component conservation, explicit
star lift, quotient-product expansion and exact star relation image.
For the complete quotient family, a star in each component is an
available forest. General graph construction, integer-kernel acquisition,
visible ranks, private-root laws and all work bounds remain ordinary.

## 5. What this changes in the source's fresh-shape operation

For a fixed forest, independent uniform seed units give independent
uniform edge quotients $h_u/h_v$. To prove it, choose one root vertex
per component. The map from vertex units to the component-root units
and forest-edge quotients is a bijection, with the inverse obtained
along the tree. The same statement holds for their squares and their
conditional private fibers.

Thus using a fixed forest reproduces exactly the source's independent
fresh-row law, with $s-c$ rows. It does not improve its private-shape
acceptance probability. The source still performs rational reconstruction,
factors the two reconstructed coordinates, tests the prescribed prime
shape, and carries out the charged top requests. Merely sharing seed
storage removes none of these operations.

Testing extra quotients may expose additional favorable public shapes.
The marginal square law of any fixed edge is still the correct uniform
one, and all public selection retains the conditional root-fiber law.
But the edge events are correlated, and reading or testing them is
work. The criterion above counts only the visible rank they actually
add, while the forest result identifies a whole reuse regime where
they add none. No joint arithmetic detector, positive expected increase
in $\eta$, or complete-cost improvement from these extra edges is
proved here. These are the operations required for a further acquisition
gain; a quadratic count of edge names is not such a gain.

## 6. A genuine seed-count gain, with the membership work retained

There is an exact probabilistic gain for a fixed eligible set, but it
does not alone reduce the arithmetic tests. Let
$G=(\mathbb Z/N\mathbb Z)^{\times2}$ and fix a public subset
$S\subseteq G$ before the seeds are sampled. Write
$\rho=|S|/|G|$. For $s\ge1$, generate independent uniform squares
$\sigma_1,\ldots,\sigma_s$. A possible edge $i\to j$, $j<i$, is
eligible when $\sigma_i/\sigma_j\in S$. Choose at most one eligible
earlier neighbor for each vertex, and choose one whenever one exists.
The resulting graph is a forest: a largest-index vertex on an
undirected cycle would require two edges directed toward earlier
vertices. Let $F$ be its edge count, and hence its seed-incidence rank.

Conditional on $\sigma_i$, the $i-1$ earlier squares are still
independent uniform points of $G$. Each belongs to the appropriate
translate of $S^{-1}$ with probability $\rho$. Therefore, for
$\rho>0$,

$$
 \mathbb EF=\sum_{i=1}^s[1-(1-\rho)^{i-1}]
          =s-\frac{1-(1-\rho)^s}{\rho}.
$$

For $\rho=0$ the forest is empty. The endpoint $\rho=1$ gives
$F=s-1$ as expected. No symmetry of $S$ under inversion is required;
the edge orientations have been fixed.

A sparse-regime probability bound follows from actual edge moments.
Let $Z$ count all eligible edges, let $W$ count unordered pairs of
eligible edges sharing a vertex, and put
$\mu=\binom{s}{2}\rho$. Distinct possible edge indicators are
pairwise independent: their two-edge graph is a forest, and the
quotient map of §5 is uniform. Consequently

$$
 \mathbb EZ=\mu,\qquad \mathrm{Var}(Z)=\mu(1-\rho),\qquad
 \mathbb EW=3\binom{s}{3}\rho^2=\mu(s-2)\rho.
$$

The chosen forest itself satisfies $F\ge Z-W$. Indeed, if a vertex
has $k$ eligible earlier neighbors, retaining one discards
$(k-1)_+\le\binom{k}{2}$ edges. These discarded-edge bounds sum
to at most $W$. If

$$
                    \mu\ge16,\qquad (s-2)\rho\le1/16,
$$

Chebyshev and Markov give respectively
$\Pr(Z<\mu/2)\le1/4$ and $\Pr(W>\mu/4)\le1/4$. Hence

$$
                            \Pr(F\ge\mu/4)\ge1/2.
$$

Thus, in this regime, $s$ seeds can supply on the order of
$s^2\rho$ independent seed contrasts. This is a valid square-root
gain in the number of seed draws relative to testing isolated pairs.
The selected edges retain the conditional private-fiber law because
selection uses only exposed squares. Their selected *public quotient
values*, however, do not have the fresh uniform law of §5.

The exact cost distinction can also be stated without a heuristic.
If the implementation scans earlier indices in a fixed order and
stops at the first eligible edge for each vertex, the expected number
of membership tests at vertex $i$ is

$$
 \sum_{j=0}^{i-2}(1-\rho)^j
             =\frac{1-(1-\rho)^{i-1}}{\rho}.
$$

The expected total is therefore exactly $\mathbb EF/\rho$ for
$\rho>0$. In the stated sparse regime this is of order $s^2$.
An implementation that explicitly evaluates every possible pair also
uses $\binom{s}{2}$ tests. Both counts remain charged, in addition
to acquiring or searching the actual public atom representatives for
the retained edges. A membership predicate or its density is not
assumed to be a free executable oracle.

If every retained edge is an actual completed S-unit row, then
$\eta=F$ and §3 applies. If $S$ only tests a rational shape or another
partial predicate, this equality does not follow: the remaining
arithmetic acquisition and outside-support kernel must still be paid.
For source applications $S$ must be fixed after the public field setup
and before these seeds; a random completion procedure is not silently
replaced by a fixed set with known density.

Finally these formulas are not an iterated bootstrap law. Reusing the
chosen quotient values as if they were fresh independent uniform
squares does not preserve the hypotheses. A genuine shared detector
with lower total work, or another proved acquisition law, is needed
to turn the seed-count gain into a complete factoring improvement.
