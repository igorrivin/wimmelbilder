# An acquired algebraic leaf resolver and its coarse-cap limit

This working note extends the affine leaf operation to any acquired
vanishing polynomial of bounded degree. All moments, the relation and
the ensuing factor tests are computed in polynomial bit work in the
input length and the **numerical degree** $D$. The operation can resolve
a large candidate set without listing it. It does not make the current
collar search polynomial: wide retained caps force a full polynomial
grid and have no such low-degree relation.

Let $N=pq$ be a distinct odd semiprime, $p<q$, and
$T=2^{\mathrm{bitlength}(N)}>N$. Let $S$ be the integer points of a
supplied bounded rational polygon, with the additional restrictions
$2\le P\le\lfloor\sqrt N\rfloor$, $P$ odd and $1\le Q<T$.
Thus $S$ contains at most one target $PQ=N$. Let $L$ include the whole
binary polygon description, $N$ and the binary box bound $T$.
The degree parameter $D\ge1$ is public; costs polynomial in $D$ are
not claimed polynomial in $\log D$.

## 1. The full moment table has a paid variable-degree construction

Acquire $M_{rs}=\sum_{(P,Q)\in S}P^rQ^s$ for $r+s\le2D$.
The affine-row decomposition in
[Gram acquisition](collar-gram-refinement.md) remains polynomial in the
facet count. A row power sum in $Q$ has degree $s+1$ in its integer
endpoints. After $P=2u+1$ and an integer source shift, all required
terms are mixed floor moments

$$
 F_{r,s}(\ell,m,a,b)=\sum_{i<\ell}i^r
       \left\lfloor\frac{ai+b}{m}\right\rfloor^s,
                   \qquad r+s\le K:=2D+1.
$$

There are $(K+1)(K+2)/2=O(D^2)$ coordinates. Signed Euclidean quotient
removal preserves total degree by the binomial theorem. Handle
$\ell=0$ and a zero reduced slope directly. For
$\ell>0$, $0<a<m$, $0\le b<m$, put

$$
 y=\left\lfloor\frac{a(\ell-1)+b}{m}\right\rfloor,
 \qquad g(t)=\left\lfloor\frac{mt+m-b+a-1}{a}\right\rfloor.
$$

For $s>0$, the same exact layer exchange gives

$$
 F_{r,s}=P_r(\ell)y^s-
    \sum_{t<y}\big((t+1)^s-t^s\big)P_r(g(t)),
 \qquad P_r(X)=\sum_{i<X}i^r.
$$

The right-hand polynomial in $(t,g(t))$ has degree at most $r+s$.
One recursive vector with parameters $(y,a,m,m-b+a-1)$ supplies every
entry. Thus the number of parameter calls follows Euclid, rather than
branching with the number of moments.

The variable-degree coefficient cost is also polynomial. For example,
construct every $P_r$ through

$$
 P_r(X)=\sum_{j=0}^r {r\brace j}\,j!\binom{X}{j+1},
$$

using the integer Stirling recurrence and successive falling-factorial
products. Their coefficient bit lengths are polynomial in $K$; all
denominators divide $(K+1)!$. Binomial expansions and substitution into
the two-variable moment basis require polynomially many operations in
$K$. If a floor-call input has $H$ bits, its normalized lengths and
moduli have $O(H)$ bits and the chain has $O(H)$ stages. Each stage's
linear transformation has coefficient heights polynomial in $H,K$;
their products and exact rational unwind therefore have polynomial
height too. This proves polynomial bit time and space in $L,D$ for
the complete polygon moment table. No increasing-dimensional lattice
counting theorem is invoked.

## 2. Acquire and test an actual polynomial relation

Index the $m_D=(D+1)(D+2)/2$ monomials $P^iQ^j$, $i+j\le D$,
by $\alpha$. Form their actual Gram matrix

$$
             B_{\alpha\beta}=\sum_{(P,Q)\in S}
                            P^{i_\alpha+i_\beta}Q^{j_\alpha+j_\beta}.
$$

Its entries are already acquired. For any rational coefficient vector
$c$, with polynomial $F_c$, the exact identity is

$$
                       c^{\mathsf T}Bc=\sum_{S}F_c(P,Q)^2.
$$

Hence a nonzero rational kernel vector yields a nonzero polynomial
$F\in\mathbb Z[P,Q]$ of degree at most $D$ that vanishes at every
actual candidate. Conversely every such relation gives a kernel vector.
If the kernel is zero, report that this leaf operation did not resolve
the node.

Exact rational linear algebra acquires a nonzero vector when one exists.
The matrix has polynomial size in $D$; its entries have
$O((D+1)\log T)$ bits. Minor bounds give polynomial bit length for an
integer kernel vector after denominator clearing. Thus the relation is
publicly constructed and verified through the acquired Gram matrix,
not supplied as a rank or polynomial oracle.

## 3. Resolve the relation even when it contains the target hyperbola

Put $f(P,Q)=PQ-N$. Repeatedly divide by this **known** polynomial to
write

$$
                         F=f^kG,\qquad f\nmid G.
$$

No general polynomial factorization is needed. Reducing each mixed
monomial by $PQ=N$ gives a remainder consisting of a polynomial in $P$
and positive powers of $Q$. The identity
$(PQ)^j-N^j=(PQ-N)\sum_{h<j}(PQ)^{j-1-h}N^h$ supplies an exact
integer quotient when that remainder is zero. Repeat at most $D/2$
times. Polynomial sizes and coefficient heights remain polynomial in
$L,D$.

If $k=0$, then $G=F$ already vanishes on all $S$; proceed to the
univariate step below. If $k\ge1$, every nontarget point has $G=0$.
Acquire

$$
                         W_0=\sum_S G^2,\qquad
                         W_1=\sum_S P G^2.
$$

These use the original moment table: $\deg G\le D-2$, so
$\deg(PG^2)\le2D-3$. If $W_0>0$, its support is precisely the unique
target point, and $W_1/W_0=p$. Test exact integrality, the original
node restrictions and $PQ=N$, then return the verified factor.
If $W_0=0$, every point of $S$ also has $G=0$. Nonnegativity makes this
an exact conclusion. The case $k=0$ requires neither of these extra
weighted readouts.

In the remaining case put $d=\deg_QG$ and form

$$
                          H(X)=X^dG(X,N/X).
$$

This is an integer polynomial of degree at most $2D$ and is nonzero.
To prove the latter, reduce $G$ modulo $PQ-N$. Its remainder has the
form $A(P)+\sum_{j\ge1}b_jQ^j$. Substitution gives distinct Laurent
powers, with coefficients $A$ and $b_jN^j$. Since $N\ne0$, that
Laurent polynomial vanishes only when the remainder is zero, which
would contradict $f\nmid G$.

Every remaining target source is therefore an integer root of $H$.
After exact square-free reduction, use a deterministic real-root
isolation algorithm with polynomial bit complexity, such as
[Sagraloff's integer-polynomial result](https://arxiv.org/abs/1011.0344).
Refine each isolating interval to width less than $1/2$, retaining
exactly encountered rational roots, and test its possible integer
against $H$. There are at most $2D$ candidates. For each, test
divisibility of $N$, compute its cofactor and verify every original
restriction. A nonzero constant $H$ simply gives no candidate.
Coefficient heights, square-free gcd computation and interval
refinement are polynomially bounded. This root search does not
enumerate divisors of a polynomial coefficient or of $N$.

Thus a nonzero acquired relation resolves the whole leaf in
$\mathrm{poly}(L,D)$ bit work, including the target-component case.
This is a genuine collective operation on algebraic candidate sets;
its failure output when the Gram matrix is nonsingular is also paid.

## 4. Polynomial degree does not remove the retained coarse caps

The [upper-cap invariant](coarse-collar-noncollinearity.md) survives all
old tangent/secant masks. Let $A\ge2$, $2A\le\lfloor\sqrt N\rfloor$,
$A\le a<b\le2A$, and $w=b-a$. Suppose

$$
                            w\ge16\sqrt{A(D+1)}.
$$

Choose an odd $P_0$ within distance one of $(a+b)/2-D$ and put
$P_j=P_0+2j$ for $0\le j\le D$. Since $w\le A$, the displayed
width condition implies $A\ge256(D+1)$; all these columns lie strictly
inside the assigned interval. The same secant estimate gives

$$
 U_{a,b}(P_D)-N/P_0
 \ge\frac{N\bigl(w^2-4(D+1)^2-64DA\bigr)}{32A^3}
 >D+1.
$$

Indeed, the distance of any extreme column from the midpoint is at
most $D+1$, and the numerator is at least $188A(D+1)$, using
$D+1\le A$ and $N\ge A^2$. With $Q_0=\lceil N/P_0\rceil$, all
$(D+1)^2$ points

$$
                    (P_j,Q_0+h),\qquad 0\le j,h\le D,
$$

are actual retained candidates in the physical box. Every polynomial
of total degree at most $D$ vanishing on this grid is zero: fix one
source column and apply the $D+1$-root test in $Q$, then apply it again
to each coefficient polynomial in the $D+1$ distinct source values.
The monomial Gram matrix therefore has no nonzero kernel there.

If a per-piece policy only adds relations of degree at most a public
$D_{\max}(n)$ to the present affine stopping rules, its completed
balanced-band leaves still need widths less than
$16\sqrt{A(D_{\max}+1)}$. There are more than
$\sqrt A/(16\sqrt{D_{\max}+1})$ such leaves. The same false-band
root-order argument gives expected visits at least

$$
                   \frac{N^{1/4}}{32\sqrt{8(D_{\max}+1)}}
$$

under that specific target-only, uniform-root-order policy. A degree
bound polynomial in $n$ does not make this bound polynomial in $n$.
The resolver remains available for another candidate family or a joint
operation, but per-piece polynomial-degree kernels alone do not bypass
the current caps. No lower bound for general factor algorithms is
asserted.

## 5. Resolve consecutive slab unions without reading every line

There is a concrete collective use of the resolver for the
[fixed-polygon slab family](fixed-slab-gram-acquisition.md). Let
$K\ge1$, $w>0$, and let $S_j$ consist of the candidates in the fixed
polygon satisfying $a+jw\le P<a+(j+1)w$, for $0\le j<K$.
For every consecutive index range,

$$
 S_{[l,r)}=\bigcup_{l\le j<r}S_j
   =S\cap\{a+lw\le P<a+rw\}.
$$

Thus its union is one supplied polygon with two extra inequalities.
All its moments and the degree-$D$ Gram test are acquired by Sections
1--2, with polynomial bit work in the full description and numerical
$D\ge1$. No catalog of the individual slab lines is read.

Assume every singleton slab candidate set has a nonzero relation of
degree at most $D$. In particular this holds when all singleton sets
are affine, a condition certified jointly by a zero fixed-slab Gram
aggregate. Empty candidate sets are included: the constant polynomial
one is a relation on them. Empty index ranges return immediately.

Starting with the full range $[0,K)$, acquire the union's degree-$D$
Gram matrix. If it is singular, construct its relation and resolve the
whole union by Section 3. If it is nonsingular, bisect the index range
and process both children. Singleton index ranges always succeed by
the stated premise, so the complete procedure terminates. It returns
a verified factor if one occurs in the family, or certifies that the
whole family has none. For the upper bound, continue the accounting
through the whole tree even after finding a factor; early exits are
not needed to obtain the bound.

Let $B_D$ be the minimum number of consecutive nonempty index blocks
partitioning $[0,K)$ such that each block's candidate union admits a
nonzero relation of degree at most $D$. The unions themselves may be
empty. This is an analysis parameter; the algorithm neither acquires
an optimal partition nor assumes it has been supplied.

Fix any such partition. A relation for a whole block also vanishes on
every subset of that block. Consequently a recursive range lying
inside one partition block passes its acquired Gram test and stops.
At a given bisection depth, any continuing range must straddle an
internal partition boundary. The ranges are disjoint, so at most
$B_D-1$ ranges continue at that depth. With at most
$\lceil\log_2K\rceil$ depths, the complete call count is

$$
                        O(1+B_D\log(K+1)).
$$

Each call includes moment acquisition, exact kernel computation and,
when applicable, the complete relation readout. Its description grows
by only $O(\log K)$ index bits. A depth-first implementation has
polynomial working storage in the input length and $D$, apart from
explicitly retained output. Thus the result is an actual
instance-sensitive collective resolver, including unsuccessful block
tests and all preparation.

In the affine-slab case there is the elementary bound
$B_D\le\lceil K/D\rceil$: group at most $D$ consecutive slabs and
multiply their nonzero line equations, using the factor one for an
empty set. The product is nonzero and vanishes on their union. This
bound need not be polynomial in the binary length of $K$.

For a public random construction of such families, a polynomial bound
on $\mathbb E B_D$ would give polynomial expected work only when the
full family preparation has a proved polynomial expected cost, $D$ and the description length
are polynomial in $n$, and the family covers every possible target
source. These conditions are not proved for the current coarse caps.
The acquired range operation is available now; a useful arithmetic
bound on its actual relation-cover size remains separate work.

The [fixed-root degree budget](fixed-root-algebraic-cover-budget.md)
now rules out a polynomial expected cover size when this family covers
the entire unchanged balanced root: even arbitrary grouping requires
$B_D>\sqrt N/(2048D)$. This does not apply automatically after new
target-preserving masks delete old nuisance candidates. The collective
resolver remains valid; a useful family must change that premise or
avoid completing the cover.
