# Compiling all readable endpoint seeds for a fixed alignment template

There is a positive acquisition theorem for a restricted but concrete search
space. Fix the numbers of base intervals, modular overlays and declared
scales. Fix their public affine coefficients before choosing overlay
endpoints. Then the entire set of endpoint seeds that make a specified
original query **structurally readable** has a polynomial-time exact count
and rank/unrank algorithm. One can find a successful seed whenever this set
is nonempty, without paying its rarity under uniform endpoint sampling.

The theorem does not establish that such a seed or template exists for every
factor query. It omits seed-dependent singleton acquisition and refined
product-range zeros, and its completeness concerns the declared scales.
It is an ordinary construction from the primary projection and Boolean
generating-function theorems below, not an implemented or executed protocol.
With fixed $e,k$ alone, a bounded row-support argument further permits a
growing explicit scale list for **existence and finding a seed**, though not
for counting or uniform sampling from its entire successful seed union.

## 1. What is fixed, what varies, and what GOOD means

Let $K=2^n$, $P=K/2$, and use odd indices $0\le u<P$. Before the search,
fix a full interval partition $I_1,\ldots,I_e$, containing all endpoints
of the original safe source/window masks. Preserve their $q$ original
tensor queries. Fix $k$ affine pairs $(a_j,b_j)$ modulo $P$ and a list
of $m$ odd scales $\beta$ modulo $K$.

The integers $e,k,m$ are constants independent of $n$. Coefficients and
base endpoints may depend on the public input $N$ and have $O(n)$ bits;
they are fixed **with respect to the seed**, not necessarily universal
numerical constants. Their acquisition and normalization are paid.
The seed consists only of

$$
 y=(L_1,U_1,\ldots,L_k,U_k),\qquad
 \mathcal Y=\{y\in\mathbb Z^{2k}:0\le L_j\le U_j\le P\}.
$$

The predicates are $F_j(u)=[L_j\le(a_ju+b_j)\bmod P<U_j]$.
Each potential atom has the fixed label $\alpha=(i,\varepsilon)$,
$1\le i\le e$, $\varepsilon\in\{0,1\}^k$. It is present precisely when

$$
 A_\alpha(y)=I_i\cap\{u:F_j(u)=\varepsilon_j\ \forall j\}
$$

is nonempty. There are at most $E_*=e2^k$ potential labels. Consider the
following explicitly restricted valued menu on its present atoms:

- ordinary symmetry/root diagonals and whole-leg margins;
- the original valid count-one promise and any fixed, previously certified
  original-local-query relations, with all coordinates retained;
- inherited base range zeros: child-atom pairs whose two fixed base cells
  have a certified product-range zero;
- all component diagonals and same-scale polars for the declared scales.

No new zero is inferred from seed-dependent refined extrema. No point star
is inferred because an atom happens to become a singleton. A fixed public
set of point stars can optionally be included by first making those points
singleton **base** cells; the number of added base endpoints must remain
fixed. Their actual inverse-partner constants are evaluated after selection.

For a specified original target tensor $T$, define GOOD to mean that its
coefficient row belongs to the coefficient span of this menu. This is a
structural condition, independent of its right-hand sides. The same
construction permits any fixed Boolean test of coefficient ranks, such as
readability of several targets or strict gain over the chosen baseline.
It does not preselect seeds by an unknown inverse-kernel value.
The requested safe query tensors are separate **target rows**, not known
equations in the menu. A previously certified relation may enter only with
its already acquired value and its fixed base-cell incidence description.

## 2. Positive flags are bounded-polytope projections

There are two kinds of flags:

$$
 A_\alpha(y)\ne\varnothing,
 \qquad \beta A_\alpha(y)\cap A_\gamma(y)\ne\varnothing.
$$

Their total number is at most $E_*+mE_*^2$, a constant for this template.
For a positive atom flag, choose the usual complement branches: a true
predicate uses $[L_j,U_j)$, while a false predicate uses either $[0,L_j)$
or $[U_j,P)$. For one branch, use variables $y,u,z_1,\ldots,z_k$, impose
$y\in\mathcal Y$, $u\in I_i$, and

$$
 Pz_j+\ell_j(y)\le a_ju+b_j\le Pz_j+r_j(y)-1.
$$

The branch endpoints are affine functions selected from $0,L_j,U_j,P$.
These are integer linear inequalities in **all** variables because the
multipliers and offsets have been fixed. Add $0\le u\le P-1$ and the
valid bounds $0\le z_j\le P$ after normalizing slopes/offsets. The result
is an explicitly bounded rational polytope of dimension at most $3k+1$.

Project its integer points onto the $2k$ seed coordinates. This returns
exactly the seeds admitting at least one branch witness, with coefficient
one per seed, irrespective of how many indices $u$ witness it. The quotient
coordinates are uniquely determined by $u$, but the projection must still
remove the multiplicity from different $u$ values.

For an overlap flag, the odd scale acts by

$$
 f_\beta(u)=\beta u+c_\beta\pmod P,\qquad c_\beta=(\beta-1)/2.
$$

Impose the left $k$ predicates, target base interval
$f_\beta(u)\in I_{i'}$, and target $k$ predicates. The latter compose as

$$
 (a_j f_\beta(u)+b_j)\bmod P
  =(a_j\beta u+a_jc_\beta+b_j)\bmod P.
$$

Reduce these new coefficients modulo $P$ before forming the polytope.
They are fixed public constants, not additional seed variables. The same
branch construction uses at most $2k+1$ quotients, so its **total** dimension,
including seeds, is at most $4k+2$. All witness coordinates have explicit
$O(n)$-bit bounds, and the binary description has $O_k(n)$ bits.

Each positive flag is a union of a constant number of these projected seed
sets. Although branch witness sets are disjoint at a fixed $u$, their seed
projections can overlap: one seed can admit indices in several branches.
Their generating functions must therefore be combined by set union, not
by ordinary addition of counts or series.

## 3. The exact external theorem chain

Use Barvinok–Woods, *Short Rational Generating Functions for Lattice Point
Problems* (JAMS 16, 2003), in its following scopes:

- Theorem 1.7 projects the integer points of an explicitly bounded rational
  polytope in fixed total dimension. It outputs a short rational generating
  function for the image **set**, with denominator index bounded by a
  function of that dimension.
- Theorem 3.6 gives polynomial intersection at fixed denominator index;
  Corollary 3.7 gives Boolean combinations when both that index and the
  number of input finite sets are fixed.
- Theorem 2.6 and its following remark compute regular specialization at
  all variables equal to one. For these finite sets it is their exact count.

These are primary-paper statements, with the relevant hypotheses retained.
[Primary paper, Theorems 1.7, 2.6, 3.6 and Corollary 3.7](https://www2.oberlin.edu/faculty/kwoods/research/gf-jams.pdf).

In particular, first apply the projection theorem separately to each
positive existential branch. Combine them into the positive flag sets.
Only **after projection** take a negative flag as $\mathcal Y$ minus its
positive flag set. All complements are relative to this finite seed
universe. No projection of an arbitrary complemented short generating
function, or unrestricted quantifier-alternation theorem, is assumed.

## 4. From flags to the entire successful seed set

For a fixed flag pattern, remove absent atom labels and build the actual
bipartite overlap graph at every declared scale. Its connected components
determine the entire aligned subspace at that scale. All coefficient rows
of the restricted menu are then fixed binary vectors:

- margins and symmetry/root-diagonal coefficient patterns depend only on
  the present atom labels;
- the known original promise and previously certified local relations use
  unchanged base-cell incidences;
- inherited range-zero rows use the fixed zero status of their parent
  base-cell pair;
- the component diagonals/polars use the fixed graph components.

Thus a finite binary span calculation determines whether the pattern is
GOOD. Its matrix dimension and number of rows are bounded by a function
of $e,k,m,q$, independent of $n$. Right-hand sides, including atom parity
margins and root memberships, are unnecessary for this structural test.
The requested target coefficient row is constructed from the same fixed
base incidences but is kept outside that known-row matrix; membership in
its span is the test, not an input equation.

Enumerate all patterns of the constant flag list. For each pattern, form
the intersection of its positive flags and finite-universe complements.
Patterns with impossible combinations automatically give the empty seed
set; they need not be declared realizable in advance. Union the pattern
sets whose structural matrix passes the target test. This constructs

$$
 \mathcal G=\{y\in\mathcal Y:T\text{ is in the declared coefficient span at }y\}.
$$

The number of patterns may be an enormous constant. It is nevertheless
fixed here. The projection and Boolean theorems therefore produce a
polynomial-size generating function for $\mathcal G$ with a fixed final
denominator index. The polynomial degree and constants may depend strongly
on $e,k,m$; no uniform polynomial in growing template size is claimed.

Specialization gives $G=|\mathcal G|$ exactly. Since
$G\le(P+1)^{2k}$, its binary output has $O_k(n)$ bits. If $G=0$, this
certifies absence of a structurally readable endpoint seed **for this
precise template and restricted menu**, not absence of useful masks in
another template or a stronger readout.

## 5. Find or sample a good seed without rejection by rarity

For $G>0$, count seeds in the compiled set subject to a coordinate prefix
and an interval bound on the next coordinate. This uses intersection with
one fresh axis-aligned prefix box, followed by regular specialization.
Each query starts from the **original compiled generating function** and
this fresh box. Do not recursively intersect the previous query's output:
that would needlessly grow the denominator index over $O(n)$ bisections.

Lexicographic unranking of a supplied integer $0\le r<G$ then takes
$O(k\log(P+1))$ such count queries, plus $O_k(n)$-bit integer arithmetic.
At each coordinate, binary-search its cumulative prefix count, subtract
the count of smaller values, and retain that coordinate. The dimension,
number of sets and denominator index in each count remain fixed.

Unranking rank zero deterministically returns a good seed. Alternatively,
draw a uniform rank below $G$ using bounded-length binary draws with
rejection; the expected number of draws is less than two. Unranking gives
an exact uniform good seed. No factor $|\mathcal Y|/G$ appears in either
method. A concrete implementation must charge random draws, all polynomial
arithmetic and output/certificate work; a finite raw-draw cap would retain
its own failure probability.

After choosing a seed, acquire its exact atom counts and declared graphs
using the [fixed-overlay construction](fixed-overlay-alignment-acquisition.md).
Compute every required marginal, root and fixed-point constant, and use
certified binary elimination to produce the original target's coefficient
and value certificate. This costs polynomial time for the fixed template.
It is not a readout obtained from a structural rank number alone.

When the safe count-one premise is true, the actual inverse kernel validates
those constants, so the returned query value is correct. If the target is
a balanced central safe-prefix query, this readout supplies its usual
constant-factor candidate reduction. A false conditional class does not
make its count-one premise true: keep the separate refutation/verification
rules, and terminate a factoring algorithm only on a proper divisor.

## 6. A growing scale list still permits exact existence and search

Keep $e,k$ fixed, but now let the explicit scale list have arbitrary length
$m$. The overlay partition and baseline are independent of which scales are
selected. Put $D=E_*^2$, a constant bound on the ordered tensor-coordinate
dimension. At any particular seed, if the target belongs to the full menu's
coefficient span, a basis witness uses at most $D$ rows beyond the baseline,
and hence at most $D$ distinct declared scales.

The checked stronger statement in
[`BoundedScaleSpanWitness.lean`](../formalization/Wimmelbilder/BoundedScaleSpanWitness.lean)
selects at most $D$ original labelled rows spanning the entire added space
by actual coordinate elimination, then takes their supplying-scale image.
The selected scales preserve this whole span and its sum with any baseline,
so every target remains readable. The subset may depend on the endpoint
seed. Components and rows for one scale depend only on that scale and the
seed, so restricting the list does not alter these rows; the
[formalization scope](bounded-scale-span-witness-formalization.md) makes
this application boundary explicit.

Enumerate all subsets of the explicit scale list of size at most $D$,
including the empty set. There are $O((m+1)^D)$. For each subset, run the
fixed-size compilation of Sections 1–5. If its good seed count is positive,
return one seed and acquire the corresponding valued target certificate.
It is also a certificate in the full menu. If every subset's count is zero,
the bounded-support argument proves that no endpoint seed makes the target
structurally readable in the full declared-scale menu.

This gives polynomial-time existence/search in the binary input size and
$m$, at fixed $e,k$. All scale-list acquisition, normalization, subset
enumeration and unsuccessful compilations are charged. The exponent may
depend strongly on $D$.

No generating function for the union of these $O(m^D)$ good sets is formed.
Different subsets can certify the same seed. The fixed-number Boolean
closure theorem therefore cannot be invoked to claim an exact full-union
count or a uniform seed from that union when $m$ grows. The extension is
the deterministic existence/find theorem, with emptiness certified by all
subset tests. Fixed-$m$ counting and uniform sampling retain their earlier
scope.

## 7. What this removes and what remains

For fixed $e,k,m$, fixed public coefficient/scale data, and the restricted
menu above, the algorithm counts all good endpoint seeds, finds one if
possible, and acquires its actual readout in time polynomial in the binary
input size. This is a genuine search reduction: a nonempty but exponentially
rare good seed pool incurs no inverse-density penalty.

For a growing explicit scale list, Section 6 removes the rarity penalty for
finding some structurally readable seed as well, at fixed $e,k$, by bounded
scale support. It does not give the same full-pool counting claim.

The unresolved arithmetic requirement is existence of a useful fixed
template on each required reached state, or a paid family of templates
with a justified success law. One may try polynomially many templates of
uniformly bounded sizes, paying for each compilation, but their useful
coverage is not proved here. A growing retained base partition makes $e$
grow; it cannot silently be treated as this constant-size case.

Allowing multipliers or declared scales to become seed variables introduces
products of variables in the witness constraints. Likewise, seed-dependent
refined product-range tests involve products of seed-dependent extrema;
adaptive singleton stars involve their acquired points and inverse partners.
Those operations are deliberately excluded from this linear template.
Any extension needs its own encoding and complexity proof.

Finally, structural readability is sufficient for a correct target readout
under valid premises, but does not compile every possible semantic one-hot
gain whose conditions depend on acquired values. The full original queries,
their constants and all outside tensor coordinates are retained throughout.
No arbitrary inverse-kernel rectangle count, all-scale catalogue, practical
complexity exponent, existing implementation or numerical success is claimed.
