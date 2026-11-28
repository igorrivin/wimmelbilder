# An acquired scale catalogue from odd mask moments

For a fixed atom partition, odd cardinality gives a constructive alignment
finder. The first physical moment determines the only possible scale, and
an exact overlap count verifies it. Enumerating atom unions therefore
acquires every scale whose aligned domain contains an odd-cardinality
mask. This strengthens the uniqueness observation in
[the interval classification](interval-scale-classification.md#4-scope-for-roots-and-interval-unions)
to an actual search algorithm.

The existing [product decoder](../formalization/Wimmelbilder/OddMaskAlignment.lean)
already checks uniqueness and candidate verification from a mask product
and an inverse-exponent certificate. Its scope leaves succinct product
acquisition open. The first moment used here instead reduces to the
already available fixed-dimensional counting interface.

The subsequent [fixed-overlay product construction](fixed-overlay-mask-products.md)
acquires that product in polynomial bit work for this representation,
using weighted counts of a degree-$n$ logarithm polynomial. The first-moment
construction below uses only ordinary unweighted counts.

The catalogue can still miss scales with entirely even component masses.
It is not an all-scale completeness theorem or a factor-prefix gain law.
No numerical experiment or new implementation is asserted here.

## 1. The first moment determines an odd-mask alignment

Let $K=2^n$, $n\ge1$, and let $G$ be its odd residues, represented by the
physical integers $1,3,\ldots,K-1$. For a mask $A\subseteq G$, define

$$
 c(A)=|A|,\qquad s(A)=\sum_{x\in A}x\pmod K.
$$

Multiplication by an odd $\gamma$ permutes $G$. Consequently,

$$
 \gamma A=B\quad\Longrightarrow\quad
 c(A)=c(B),\qquad \gamma s(A)=s(B)\pmod K.
$$

The second identity sums the actual multiplied physical residues; reducing
each product changes the integer sum only by a multiple of $K$.
Because every point is odd, $s(A)\bmod2=c(A)\bmod2$. If $c(A)$ is odd,
$s(A)$ is invertible modulo $K$, and hence

$$
                    \gamma=s(B)s(A)^{-1}\pmod K.
$$

Thus a supplied pair of odd-cardinality masks requires one candidate,
followed by an exact verification. If their cardinalities differ, reject
first. Otherwise the candidate is a unit, and

$$
             |\gamma A\cap B|=|A|\quad\Longleftrightarrow\quad\gamma A=B.
$$

Odd modular inversion and the final multiplication have a coarse
$O(n^2)$ schoolbook bit bound. Moment acquisition and the overlap test
remain separate paid operations. For supplied interval unions, the moments
are elementary arithmetic-progression sums and the existing floor-sum
overlap procedure applies. For fixed modular overlays, the next section
acquires the moments without expanding physical runs.

## 2. First moments are ordinary fixed-dimensional counts

Use the interface in
[fixed-overlay alignment acquisition](fixed-overlay-alignment-acquisition.md):
$P=K/2$, physical points $x=2u+1$, an $e$-cell interval partition of
$0\le u<P$, and $k$ fixed affine modular predicates. There are at most
$E\le e2^k$ nonempty Boolean atoms. A true predicate selects one band;
a false predicate selects one of two disjoint complementary bands.

For one branch, the existing polytope has coordinates
$(u,z_1,\ldots,z_k)$ and inequalities

$$
 s\le u\le t-1,\qquad
 Pz_j+\ell_j\le a_ju+b_j\le Pz_j+r_j-1.
$$

Every admitted $u$ has exactly one quotient tuple. Add one integer
coordinate $v$ with

$$
                            0\le v\le2u.
$$

There are exactly $2u+1$ such values. The resulting lattice count is
therefore the actual first physical moment of this branch. Its dimension
is at most $k+2$, it is bounded, and all coefficients have $O(n)$ bits.
The branch pieces remain disjoint. Summing their counts acquires each
atom's moment as an integer, then reduction gives its residue modulo $K$.
The moment is at most $P(K-1)<K^2$, so its output has at most $2n$ bits.

This uses precisely the fixed-dimensional bounded-polyhedron counting
theorem already cited in the fixed-overlay note. No additional weighted
generating-function theorem, seed-dependent inverse constraint, or
enumeration of the quotient range is needed. Across all patterns and base
cells, at most $e3^k$ branch counts acquire all moments; the original
dimension-$k+1$ counts acquire all cardinalities. The finite
[quotient-count core](fixed-overlay-quotient-count-formalization.md)
checks the original unique-quotient encoding, not the algorithmic
complexity or this additional counting coordinate.

## 3. Generate the finite public catalogue

Let $A_1,\ldots,A_E$ be the realized disjoint atoms. Acquire their exact
cardinalities $c_i$ and moments $s_i$. A subset $I\subseteq\{1,\ldots,E\}$
represents the union $A_I$, with

$$
                  c_I=\sum_{i\in I}c_i,\qquad
                  s_I=\sum_{i\in I}s_i\pmod K.
$$

Enumerate the subsets with odd $c_I$. For each ordered pair $I,J$ of
these subsets, optionally retaining only equal exact cardinalities, form

$$
                         \gamma_{I,J}=s_Js_I^{-1}\pmod K.
$$

Pay for normalization, inverses, products, subset records and scale
deduplication. The inverse for a fixed $I$ can be reused. If at least one
$c_i$ is odd, toggling that atom pairs the even and odd subsets, so exactly
$2^{E-1}$ subsets have odd cardinality. There are at most
$4^{E-1}$ candidate pairs and at most

$$
                       m\le\min(K/2,4^{E-1})
$$

distinct scales. If every atom has even cardinality, this catalogue is
empty. Reversing $I,J$ gives the inverse candidate, so the generated scale
set is inverse-closed.

For every acquired scale, construct the actual atom-overlap graph using
the existing dimension-$2k+2$ counts. This verifies any proposed pair and
also acquires the entire aligned domain at that scale. It is unnecessary
to repeat the graph acquisition for duplicate candidates.

The unfiltered moment catalogue is already a valid supplied scale list.
Even if a candidate was not generated by a genuine odd-mask alignment,
its acquired full menu may be useful. Such rows need not be discarded.
The exact classification below is an optional flag on the acquired
catalogue, not a reason to delete otherwise valid valued rows.

## 4. Exact coverage and the even-domain exception

Let $U$ be the binary space of functions constant on the atoms, and put

$$
 D_\gamma=\{f\in U:T_\gamma f\in U\},\qquad
 \epsilon(f)=\sum_{x\in G}f(x)\in\mathbb F_2.
$$

The actual bipartite overlap graph gives a basis of $D_\gamma$ by its
left component unions. Corresponding left and right component unions have
equal cardinality because multiplication by $\gamma$ is a bijection.
Consequently the following are equivalent:

1. $\epsilon|_{D_\gamma}$ is nonzero.
2. Some atom-union mask of odd cardinality has an atom-union image under
   $\gamma$.
3. Some overlap component has odd left mass.

Every scale satisfying these conditions occurs in the moment catalogue:
use the odd aligned union and its image as $I,J$ in the moment formula.
Conversely, among the acquired candidates, those whose graphs have an odd
component are exactly the scales satisfying these conditions. Thus that
flag gives an exact catalogue of the odd-domain scales.

There is also a useful spanning statement. If $o\in D_\gamma$ has
$\epsilon(o)=1$, then every even $f\in D_\gamma$ satisfies

$$
                         f=o+(o+f),
$$

and both summands on the right are odd. Therefore the odd masks span all
of $D_\gamma$. The full component basis and its diagonal/polar rows are
acquired once the scale is found; it is not necessary to materialize all
odd masks to represent that domain. This argument does not treat a
quadratic diagonal map as linear.

The only scales not guaranteed to be covered are those for which every
overlap component has even mass, equivalently $\epsilon|_{D_\gamma}=0$.
These are exactly the scales excluded by the flagged odd-domain
subcatalogue, although some may occur incidentally in the unfiltered list.
Those domains can be nonzero and their rows can carry useful information.
If all original atom masses are even, every union is even and this method
alone finds no scale. Odd-mask spanning must not be promoted to coverage
of these all-even domains.

## 5. Full valued acquisition and cost

At each candidate scale, retain the entire component alignment menu.
The diagonal values are counts of at most four roots of
$\gamma x^2=N\pmod K$ in the component mask; same-scale polars have
value zero. All root acquisition, memberships, ordinary baseline rows,
point corrections, coordinates and elimination remain charged as in the
fixed-overlay construction. No arbitrary cross-scale polar is declared
known. Since the atom partition is unchanged, every original source,
cofactor and requested prefix mask remains its original atom union.

Write $\mathcal C_d(n)$ for a polynomial bit-work bound for the stated
fixed-dimensional count instances. A coarse acquisition envelope is

$$
 O_k\!\left(
 e3^k\mathcal C_{k+2}(n)
 +4^E\,\mathrm{poly}(n,E)
 +mE^2\mathcal C_{2k+2}(n)
 +\mathrm{poly}(n,e,E,m,q)
 \right).
$$

The last polynomial includes complete valued-row construction and
elimination, not just candidate generation. With $m\le4^{E-1}$, ordinary
streaming row elimination gives the simpler envelope
$4^E\mathrm{poly}_k(n,e,E,q)$: the work per candidate and per row is
polynomial in the fixed coordinate dimension $E^2$, and output writing
is included. Streaming elimination keeps at most $E^2$ independent
original rows with their actual values; readout provenance can refer to
that selected family, rather than growing an unnecessary coefficient
vector indexed by every discarded row. For the safe prefix interface $q=O(e)$, this is
$4^E\mathrm{poly}_k(n,e,E)$. It is polynomial in $n$ for fixed $k,E$,
and also when $k$ is fixed and $E=O(\log n)$. No claim of polynomiality
for general growing $E$ or growing $k$ follows.

This is deterministic catalogue acquisition for each supplied atom
partition. Useful target readout, one-hot loss, and expected descent still
require their own arithmetic statements. In particular the moment-derived
scales depend on the chosen overlay endpoints. The existing endpoint-seed
generating-function compiler fixes its scale coefficients before varying
those endpoints. This note does not compile the seed set of a
moment-derived scale policy, or insert a seed-dependent modular inverse
into a linear polytope. It can be used after a public partition is chosen,
with its complete acquisition work charged.

## 6. Checked finite arithmetic core

[OddMomentScaleCatalogue](../formalization/Wimmelbilder/OddMomentScaleCatalogue.lean)
checks actual finite-sum transport under unit multiplication, derives the
odd moment's coprimality from the odd cardinality of an actual dyadic-unit
mask, constructs its inverse unit, and proves the unique candidate and
image-test equivalence. It also checks the exact extra-coordinate witness
count $\sum(2u+1)$. The
[formalization scope](odd-moment-scale-catalogue-formalization.md) separates
these statements from the ordinary fixed-dimensional acquisition,
catalogue coverage and complexity proofs above.
