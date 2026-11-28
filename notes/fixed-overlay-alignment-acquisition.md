# Fixed-overlay alignment acquisition by lattice counting

For a fixed number of modular predicates, complete alignment readout over a
**supplied finite list of scales** has a polynomial acquisition algorithm,
even when the multipliers have large numerical value. The construction uses
fixed-dimensional lattice counting, not enumeration of every preimage run.
This is an ordinary algorithmic reduction. It is not an implementation,
an experimental result, a complete catalogue of all unit scales, or a useful
factor-prefix progress theorem.

The [finite quotient-count formalization](fixed-overlay-quotient-count-formalization.md)
checks the actual canonical quotient tuple, its bijection and exact finite
count, including unrestricted integer quotients. The lattice-counting
algorithm, transformed overlaps and acquisition costs below remain ordinary
proofs.

## 1. Preserve the interval queries, then overlay k predicates

Put $K=2^n$, $P=K/2$, and represent physical odd residues by $x=2u+1$,
$0\le u<P$. Let $I_1,\ldots,I_e$ be a supplied interval partition of this
index domain, containing every endpoint of the original safe source and
cofactor masks. These original masks and their tensor queries remain unions
of base cells.

Fix $k$ independently of $n,e$. Supply normalized predicates

$$
 F_j(u)=[L_j\le(a_ju+b_j)\bmod P<U_j],
 \qquad 0\le a_j,b_j<P,\quad0\le L_j\le U_j\le P.
$$

Odd slopes are permitted but not required for this counting construction.
All coefficients and endpoints have $O(n)$ bits. Normalizing a longer raw
input incurs its actual input-length cost.

The refined atoms are the nonempty sets

$$
 A_{i,\varepsilon}=I_i\cap\{u:F_j(u)=\varepsilon_j\text{ for every }j\},
 \qquad\varepsilon\in\{0,1\}^k.
$$

There are at most $E=e2^k$ atoms. They form a genuine disjoint full-domain
partition; the old $q$ safe query labels do not change. It is unnecessary to
encode the $e$ mutually exclusive base cells as $e$ independent Boolean
predicates. This is the reason the atom bound is $e2^k$, rather than
$2^{e+k}$. Explicit incidences and query coefficients remain paid.

## 2. Actual atom counts are fixed-dimensional lattice counts

For a true predicate use the one band $[L_j,U_j)$. For a false predicate use
the disjoint alternatives $[0,L_j)$ and $[U_j,P)$, dropping empty bands.
For any selected combination of bands $[\ell_j,r_j)$ and base interval
$[s,t)$, form the closed rational polytope in variables
$(u,z_1,\ldots,z_k)$:

$$
 \begin{aligned}
 s\le u&\le t-1,\\
 Pz_j+\ell_j\le a_ju+b_j&\le Pz_j+r_j-1
       \qquad(1\le j\le k).
 \end{aligned}
$$

Its integer points are in bijection with the corresponding atom piece.
Given a valid integer $u$, the only possible coordinate is

$$
                  z_j=\left\lfloor\frac{a_ju+b_j}{P}\right\rfloor.
$$

Conversely, the inequalities put $a_ju+b_j-Pz_j$ in $[0,P-1]$,
so that $z_j$ is this quotient and its remainder is in the selected band.
There is one lattice point per admitted index, not an unaccounted quotient
multiplicity. Moreover $0\le z_j\le a_j$ at integer points, since
$a_ju+b_j<(a_j+1)P$. The real polytope is bounded as well: $u$ is bounded
and each displayed pair of inequalities bounds $z_j$.

Every piece has dimension at most $k+1$, $O(k)$ inequalities and $O_k(n)$
input bits. Empty and lower-dimensional pieces are allowed. The branch
pieces are disjoint, so summing their integer counts gives the exact atom
count. Across all patterns of one base cell there are at most $3^k$ band
choices, a constant when $k$ is fixed.

This invokes a proved polynomial algorithm: Barvinok–Pommersheim,
*An Algorithmic Theory of Lattice Points in Polyhedra*, Theorem 4.4 and
Algorithm 5.2, compute the integer-point count of a bounded rational
polyhedron in time polynomial in its binary description for fixed dimension.
The generating-function specialization is part of that counting algorithm.
It is not an assumed constant-time count oracle.
[Primary source, pp. 109–112](https://library.slmath.org/books/Book38/files/barvinok.pdf).

Thus all atom counts, empty-atom removals and their parity margins are
polynomially acquired for fixed $k$. The numerical sizes of $a_j$ do not
enter as loop lengths. The polynomial degree and constants may depend on
$k$; this is not a uniform polynomial claim when $k$ grows.
Every count is at most $P$ by the bijection, so its output has $O(n)$ bits.

## 3. Exact transformed-atom overlap counts

Let a supplied odd scale $\beta$ act on indices by

$$
 f_\beta(u)=\beta u+c_\beta\pmod P,\qquad c_\beta=(\beta-1)/2.
$$

To count $\beta A_{i,\varepsilon}\cap A_{i',\eta}$, count indices $u$
in the left base interval and impose three groups of conditions:

- the $k$ left overlay predicates with pattern $\varepsilon$;
- the target base condition $f_\beta(u)\in I_{i'}$;
- the $k$ target overlay predicates evaluated at $f_\beta(u)$, with pattern $\eta$.

The last group is again affine modular data, because

$$
 (a_j f_\beta(u)+b_j)\bmod P
  =(a_j\beta u+a_jc_\beta+b_j)\bmod P.
$$

Reduce the new slope and offset modulo $P$, paying the multiplication and
reduction. The target base interval is one more modular band. Splitting
false predicates into their two disjoint bands gives at most $2^{2k}$
branches. Each branch has at most $2k+1$ modular conditions and one ordinary
base interval. The same unique-quotient construction therefore has dimension
at most $2k+2$, independent of $n,e,\beta$.

Multiplication by $\beta$ is a bijection on odd residues. Consequently this
index count is exactly the overlap cardinality; it neither forgets nor
repeats a target point. Fixed-dimensional counting gives every overlap in
polynomial binary-input time. In particular, one can determine positivity
exactly without enumerating the unit domain.

## 4. Acquire the complete alignment family for declared scales

Supply a finite list $\mathcal S$ of $m$ odd canonical scales, with all list
construction, normalization and deduplication paid. For each scale, use the
$E^2$ overlap counts as the edges of the actual bipartite atom graph. The
partition is full, so there are no uncovered OUT points. Connected components
provide the complete paired-union basis:

$$
 U_C=\bigcup_{i\text{ on the left of }C}A_i,\qquad
 V_C=\bigcup_{j\text{ on the right of }C}A_j=\beta U_C.
$$

The equality follows from the actual graph: every point in a left atom
maps into a right atom of its component, and the inverse bijection gives the
reverse containment. More generally, a function constant on every original
atom has an atom-constant translated image exactly when its coefficients are
constant on these components. Thus this is the **whole** aligned subspace
for that declared scale, not merely the originally supplied packet masks.

Its diagonal and same-scale polar values are acquired exactly:

$$
 \kappa_N(U_C,V_C)
   =\sum_{\beta x^2=N\bmod K}1_{U_C}(x),\qquad
 \kappa_N(U_C,V_D)+\kappa_N(U_D,V_C)=0.
$$

The first expression uses at most four odd dyadic roots and ordinary atom
membership, polynomial in $n$ and the supplied descriptions. The second is
the usual paired swap in common scale coordinates. No arbitrary cross-scale
polar is declared known. Root, inverse, membership, coefficient, provenance
and output costs are all retained.

The usual exact baseline is available as well. Counts give both whole-leg
margins. Ordinary diagonals use the roots of $x^2=N\bmod K$, and ordinary
polars have value zero. Source/window promises retain their original
arithmetic premise and coefficients. A singleton atom's point is found by
binary search using its exact counts with an additional interval bound,
taking $O(n)$ count calls. Its full point-star correction follows from the
actual inverse partner. No parity-only count is used to recognize a singleton.

For every nonempty atom, the same count search acquires its actual minimum
and maximum index. Their physical extrema provide sound product-range-zero
rows. Noncontiguous atoms can have loose interval hulls; the range test may
miss additional zeros but does not invent one. All previously certified
base-interval range zeros remain valid after refinement.

Enumerating the finite components' diagonal/polar bases and applying exact
binary elimination acquires the complete local relation/value space for the
baseline plus **all scales in $\mathcal S$**. It then supports the usual
one-hot postprocess when its safe count-one premise is valid. Full proof
transport and any class-refutation interpretation remain explicit operations.

## 5. Polynomial scope and the remaining route

For fixed $k$, $E\le e2^k$. Atom acquisition uses at most $e3^k$ fixed-dimensional
counts; extrema use $O_k(nE)$ more, and all declared overlap graphs use
$O_k(mE^2)$ counts in dimension at most $2k+2$. Each polytope has $O_k(n)$
input bits. The remaining root, graph, tensor and dense elimination work is
polynomial in $n,E,m,q$; for the usual safe prefix family $q=O(e)$, this is
polynomial in $n,e,m$. Even straightforward enumeration of $O(mE^2)$ rows
and dense reduction in $E^2$ coordinates suffices for this polynomial claim.
No unproved fast elimination or cost-free counting step is required.

This proves ordinary acquisition/readout complexity for the specified
interface, including large numerical multipliers. It supplies neither the
current repository's missing general fixed-dimensional implementation and
replay contract nor a claim that its existing three-dimensional native or
finite-jet code implements this higher-dimensional construction. The
[single-carry lattice note](single-carry-lattice-generating-function.md)
provides related background; its narrower implementation scope is unchanged.

The interval endpoint catalogue does **not** automatically enumerate every
useful scale for Boolean atoms. The completeness above is relative to the
explicit list $\mathcal S$. A polynomial-size useful scale-selection law,
or a new complete all-scale catalogue theorem, is a separate task. So is
positive candidate loss relative to paid acquisition work.

Finally, keeping fresh modular predicates forever can make $k$ grow and
invalidate the fixed-dimensional bound. One possible policy rebuilds a
constant-size overlay on the retained interval partition at each trial,
discarding old global rows while retaining certified interval candidate
filters and their paid proofs. That is sound only with explicit filter and
query transport; it may lose useful information. It does not supply a
progress law. The conditional expected-work criteria continue to apply to
the actual acquired cost and candidate loss on the same reached history.
