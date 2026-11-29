# Joint Gram acquisition for fixed-polygon slabs

For one supplied rational polygon, the sum of the Gram determinants of
an arbitrarily long uniformly spaced slab family is computable in
polynomial bit work. The same construction acquires every index-range
sum, permits exact Gram-weighted sampling, and lists the noncollinear
slabs with polynomial work per output and per index bit. These are
actual joint operations; the numerical number of slabs is not an initial
loop length.

The polygon must remain fixed as the slab index varies. This does not
yet acquire the corresponding sum for newly imposed indexed tangent
collars, or collectively resolve the product equation in all affine
slabs.

## 1. The actual family and aggregate

Let $\Omega$ be a bounded rational polygon, given by binary affine
inequalities, and let

$$
 S=\{(P,Q)\in\Omega\cap\mathbb Z^2:
                  1\le P,Q<T=2^n,\ P\text{ odd}\}.
$$

The facet count is part of the input; it need not be constant. Supply
rationals $a$, $w>0$ and a positive integer $K$ in binary. Define

$$
 S_j=\{(P,Q)\in S:a+jw\le P<a+(j+1)w\},
                       \qquad 0\le j<K.
$$

Every point belongs to at most one slab. For any integer index range
$0\le l\le r\le K$, put

$$
                   A(l,r)=\sum_{j=l}^{r-1}\Gamma(S_j),
$$

where $\Gamma$ is the actual six-moment determinant of
[collar Gram refinement](collar-gram-refinement.md). In particular
$A(l,r)\ge0$, and it vanishes exactly when every candidate set in the
range is empty, a singleton, or collinear. This is a statement about
the integer candidates, not the real polygon's area.

Let $L$ denote the total binary input length, including all inequalities,
$a,w,K,l,r$ and the binary box bound $T$. Thus $L\ge n+1$;
constructing $T=2^n$ and writing $O(n)$-bit outputs are charged.
We will acquire $A(l,r)$ exactly in
$\mathrm{poly}(L)$ bit work. The polynomial has fixed dimension-dependent
constants.

## 2. A seven-variable identity with a paid unweighted lift

Use integer variables

$$
                 (u_1,Q_1,u_2,Q_2,u_3,Q_3,j),
                 \qquad P_i=2u_i+1.
$$

Impose $(P_i,Q_i)\in\Omega$, the physical box restrictions,
$l\le j\le r-1$, and, for all three points,

$$
                       a+jw\le P_i<a+(j+1)w.
$$

These are rational affine inequalities in seven variables, because
$a,w$ and the parent polygon are fixed. They define a bounded rational
polytope $\mathcal P(l,r)$. To use closed inequalities, clear positive
denominators in a strict inequality and decrease its integer upper
bound by one. This preserves exactly its integer points, including
points on a source boundary. Empty ranges return zero immediately.

For an ordered triple write

$$
 \Delta=(P_2-P_1)(Q_3-Q_1)-(Q_2-Q_1)(P_3-P_1).
$$

The ordered-triple Gram identity gives

$$
                   6A(l,r)=\sum_{z\in\mathcal P(l,r)\cap\mathbb Z^7}
                                             \Delta(z)^2.
$$

Each actual ordered triple in one admitted slab appears exactly once,
with that slab's unique index $j$. Repeated points are allowed and
contribute their actual zero determinant.

For explicit conversion to integer slab parameters, write $a=A/B$
and $w=U/V$ with $B,U,V>0$. The slab index is
$\lfloor(BVP-AV)/(BU)\rfloor$. Thus the checked quotient uses
$C=BV$, offset $-AV$ and positive denominator $D=BU$; the three
linear tests are exactly the original rational slab bounds.

The checked [FixedSlabGram source](../formalization/Wimmelbilder/FixedSlabGram.lean)
proves the actual integer quotient/slab equivalence, the fiber Gram
identity, and its common-index aggregation and linear-test form. Its
[scope note](fixed-slab-gram-formalization.md) leaves rational parameter
conversion, the polytope construction, auxiliary-variable acquisition,
enumeration, sampling and all bit costs ordinary.

No weighted-count oracle is necessary to acquire the right side.
Expand the six degree-two monomials of $\Delta$ and square them.
There are at most 36 terms before combining, each an integer coefficient
times a degree-four monomial in the positive physical coordinates
$P_i,Q_i$. For each occurrence of a coordinate $x$ in such a monomial,
introduce a separate auxiliary integer variable $z_x$ with

$$
                             0\le z_x<x.
$$

For a fixed base point, these four variables have exactly the monomial's
value as their number of choices. Their bounds are affine even when
$x=P_i=2u_i+1$. Thus every monomial sum is an ordinary, unweighted
lattice-point count in dimension at most eleven. Repeated coordinate
factors use independent auxiliary variables. Signed expansion
coefficients are combined only after these exact counts, and the
result is divided exactly by six.

The external ingredient is the fixed-dimensional rational-polytope
counting algorithm of
[Barvinok--Pommersheim, Theorem 4.4 and Algorithm 5.2, printed pp. 109--112](https://library.slmath.org/books/Book38/files/barvinok.pdf).
It constructs a polynomial-size rational generating function and
specializes it at one by a generic direction and fixed-order residue
calculation. For each fixed dimension, its construction and exact count
have polynomial bit cost in the binary inequalities. Here the maximum
dimension is eleven and the number of calls is an absolute constant.
This is the same counting ingredient already used in
[fixed-overlay acquisition](fixed-overlay-alignment-acquisition.md),
with the present monomial lift removing the need for a separate
polynomial-weight theorem. No repository implementation or fresh
execution of that algorithm is asserted.

All input inequalities have polynomial length in $L$. Their real
polytopes are bounded; empty and lower-dimensional cases are included
in the fixed-dimensional counting construction. Each base triple has
at most one $j$, fewer than $T^6$ base triples occur, and a monomial
weight is less than $T^4$. Each lifted count therefore has $O(n)$
output bits. The finite signed combination and final exact division
also have polynomial bit cost. This proves the claimed acquisition
bound, including preparation and output.

## 3. Exact sparse listing and a joint sampling operation

Let $H$ be the number of indices $j\in\{0,\ldots,K-1\}$ with
$\Gamma(S_j)>0$. The following procedure lists precisely those indices.
Acquire $A(0,K)$. If it is zero, return an empty list. Otherwise bisect
the index range, acquire each child's aggregate, discard its zero
ranges and recurse on its positive ranges. A positive singleton range
outputs its one noncollinear slab and its already acquired Gram value.

At each of the $O(1+\log K)$ depths, every retained range contains a
distinct portion of the $H$ output indices. Therefore at most
$O(1+H\log(K+1))$ range queries are made. Each costs polynomial work
in the original input length; source ranges introduced by bisection
have $O(\log K)$ bits. A depth-first traversal uses polynomial working
space apart from retained output. This is output-sensitive enumeration,
not a polynomial bound on $H$.

There is also an exact sampling operation that does not enumerate the
positive indices. If $A=A(0,K)>0$, draw a uniform integer
$R\in\{0,\ldots,A-1\}$. Rejection from the least power of two at
least $A$ uses fewer than two draws in expectation. At each index bisection, acquire
the left aggregate $A_L$. Go left if $R<A_L$; otherwise replace
$R$ by $R-A_L$ and go right. After at most $\lceil\log_2K\rceil$
steps, the output index satisfies

$$
                   \Pr(j)=\frac{\Gamma(S_j)}{A(0,K)}.
$$

The nonnegative integer weights and all branch probabilities here are
acquired exactly. Moreover same-slab triples form a subset of all
parent triples, so

$$
                        A(0,K)\le\Gamma(S)<4T^{10}.
$$

Consequently the rank has $O(n)$ bits, and the sampler has polynomial
expected bit cost in $L$, for every fixed input. When $A=0$ it reports
that condition and draws nothing. This is a sample proportional to Gram
volume; it is not a uniform sample of slabs, candidates, or target
factors.

## 4. What the joint query resolves, and what it retains

The range test skips an arbitrary number of affine slabs while listing
noncollinear slabs. It does not certify that those skipped slabs have
no factor pair. The affine leaf resolver is polynomial for one acquired
slab, but the above range query does not execute all those resolvers
collectively. For example, take width-one slabs in an odd-source box.
Each slab has at most one source coordinate, hence all its candidates
lie on a vertical line and every Gram value is zero. Such a box can
still contain the unknown factor row. The zero profile is therefore
not a product-exclusion certificate.

The same construction works with any supplied fixed polygon having a
polynomial-size retained list of affine masks. It also allows affine
slab coordinates after a fixed rational linear change, provided the
physical coordinate restrictions and the monomial lift remain explicit.
It does not apply unchanged when the polygon itself depends on $j$
through the new tangent/secant geometry. For an endpoint
$c_j=a+jw$, the tangent constraint is

$$
                           Qc_j^2\ge N(2c_j-P),
$$

and the secant constraint contains $Q c_j(c_j+w)$. These are not
affine in the joint integer variables $(P,Q,j)$; the $j^2Q$ terms
survive denominator clearing. Naming these as extra coordinates would
also require their nonlinear defining equations. The fixed-dimensional
linear counting theorem above does not supply that step.

The acquired aggregate, sparse listing and exact weighted sampler are
new operations for a fixed-mask slab family. Turning either them or a
nonlinear extension into a collective factor resolver remains additional
work. No polynomial factoring bound follows from this note.
