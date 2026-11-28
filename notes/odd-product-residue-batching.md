# Acquired states for all odd residue branches

Work in $R=\mathbb Z/N\mathbb Z$, where $N=pq$ for distinct odd primes
$p<q$. The factor-first even-cutoff route asks for a factor from

$$
                         O_b=\prod_{j=0}^{b-1}(2j+1).
$$

On $p\le2b<\min(2p,q)$ its gcd with $N$ is $p$. This note tests an
explicit residue-batching state and its unit-pivot separators. All values
must be acquired; the formulas do not assert a new polynomial-time bound.
The positive sharing result is Section 4: an entire declared prefix family
of one progression is acquired jointly in $\widetilde O(\sqrt L+v)$ ring
operations, with every original prefix residue preserved.

## 1. A public state and exact update

For $b\ge1$, choose a power of two $1\le d\le b$, set $D=2d$, and write
$b=dm+t$ with $m\ge1$ and $0\le t<d$. The case $b=0$ returns one;
choosing $d>b$ merely puts all factors in the tail. Define

$$
                     Q_m(X)=\prod_{j=0}^{m-1}(X+j).
$$

Since $D$ is a unit modulo odd $N$, the exact branch values are

$$
 V_r=D^m Q_m((2r+1)D^{-1})\quad(0\le r<d),
 \qquad
 O_b=\left(\prod_{r<d}V_r\right)
             \prod_{r<t}(2r+1+Dm).
$$

Each $V_r$ is the product of the first $m$ terms in one odd residue class
modulo $D$. The extra $t$ factors are precisely the final incomplete row.
This is the actual decomposition of all factors, not independent sampling
of residues. The polynomial state has the division-free updates

$$
 Q_{2m}(X)=Q_m(X)Q_m(X+m),\qquad
 Q_{m+1}(X)=Q_m(X)(X+m),\qquad Q_0=1.
$$

Acquire $Q_m$ by a product tree, then its $d$ requested values by a monic
remainder tree, and finally multiply the values and tail. No difference
between evaluation points is inverted. The [existing monic block proof](binomial-factorial-block-acquisition.md)
therefore gives paid work $\widetilde O((m+d+1)n+\mathrm{poly}(n))$ with
fast multiplication, where $n=\mathrm{bitlength}(N)$, and corresponding
degree-sized storage up to logarithmic factors. A proper gcd found during
acquisition can stop the computation; a gcd equal to $N$ is not a factor.

This state shares one acquired polynomial across all residue branches.
Its polynomial coefficient list has $m+1$ entries, and evaluation/output
work covers $d$ branches. Since

$$
                   m+d\ge b/d+d-1\ge2\sqrt b-1,
$$

balancing the two dimensions recovers the classical square-root block
bound. The inequality applies to a completed explicit-coefficient,
all-value batch for every $d$; randomizing its aspect ratio does not shrink
that full-state size. It is not an expected-work lower bound for a factor
algorithm that may stop at an early proper gcd, or for another representation.

## 2. The actual translation separator has full small-characteristic rank

One proposed further compression is to close all translated block queries
under a small linear state. For a supplied unit $h$ and any $a\in R$, let

$$
                         u_j=Q_m(a+hj)\quad(j\ge0).
$$

When $m<p$, its $m$th forward difference is $m!h^m$, a unit in $R$.
Newton's finite-difference identity gives

$$
 \sum_{j\ge0}u_jz^j
   =\frac{P(z)}{(1-z)^{m+1}},\qquad P(1)=m!h^m.
$$

The numerator is a unit modulo $1-z$ and thus modulo $(1-z)^{m+1}$.
Consequently every normalized constant-coefficient recurrence for the
whole sequence, even an eventual one, has order at least $m+1$; the
displayed denominator attains that order. This uses the actual fixed
polynomial $Q_m$, not an arbitrary-polynomial input family.

The acquired Hankel separator has an equally explicit certificate:

$$
 \det\bigl(u_{i+j}\bigr)_{0\le i,j\le m}
   =(-1)^{m(m+1)/2}\bigl(m!h^m\bigr)^{m+1}.
$$

To verify it, expand $Q_m(a+h(X+Y))$ in powers of $X,Y$. Its coefficient
matrix is anti-triangular with anti-diagonal
$h^m\binom mi$. Evaluating at $X,Y=0,\ldots,m$ multiplies its determinant
by the square of the Vandermonde determinant $\prod_{j=1}^m j!$, giving
the formula. Thus both prime-component ranks are exactly $m+1$.

The smaller-CRT-rank pivot criterion cannot provide a smaller rank bound
for this whole-translation separator. This gives no such lower bound for
a smaller fixed list of $d$ queries. Individual acquired entries may
nevertheless be nonunits and already reveal a factor; unit determinant
does not exclude that exit. Nor does the recurrence-order statement rule
out a query-specific scalar method that never builds this separator.

## 3. What overlap and the fixed input relation really permit

For $P_{r,D}(k)=\prod_{j<k}(r+Dj)$, cancellation as an integer product gives

$$
 P_{r+sD,D}(k)P_{r,D}(s)
       =P_{r,D}(k)P_{r+kD,D}(s).
$$

After acquiring a base value, an overlapping shift can therefore be
updated with $O(s\,\mathrm{poly}(n))$ paid endpoint work if the removed
product is a unit. A proper nonunit gcd is a factor; a zero residue cannot
be divided out. Different odd residues in Section 1 have disjoint literal
factors, so this overlap identity does not acquire their initial values.

The fixed-$N$ half-exponent relation also has an exact normal form. If
$De=aN-r$ as integers, then

$$
             D^k\prod_{j<k}(e-j)=(-1)^kP_{r,D}(k)\pmod N.
$$

The multiplier $a$ disappears. Repeatedly renaming the upper index using
this congruence does not by itself leave the progression-product family.

## 4. A positive shared-prefix compiler for one fixed progression

There is a stronger acquired bound when the requested objects are many
prefixes of the **same** progression. Given $v$ declared lengths
$0\le k_i\le L$, fixed upfront, and fixed $r,D\in R$, all values
$P_{r,D}(k_i)$ can always be computed
with

$$
              \widetilde O\bigl(\ell+L/\ell+v\bigr)
$$

ring operations for any positive block width $\ell\le\max(1,L)$.
For $L=0$ every value is one. For $L\ge1$, choosing
$\ell=\lceil\sqrt L\rceil$ gives
$\widetilde O(\sqrt L+v)$ ring operations. For $L\le N$, the conservative
bit bound is $\widetilde O((\sqrt L+v)n^2)$ with schoolbook residue
arithmetic; the linked monic-block construction gives faster bit bounds.
The retained trees, points, full-block prefixes and outputs use
$\widetilde O((\ell+L/\ell+v)n)$ bits.
This is an actual joint-prefix construction, not a sum of independently
charged single-query bounds.

First acquire $G(X)=\prod_{j<\ell}(X+Dj)$ and evaluate it at
$x_t=r+D\ell t$ for all full blocks through $L$. Their successive
products give all full-block prefix values, using
$\widetilde O(\ell+L/\ell)$ ring operations. For
$k_i=q_i\ell+s_i$, only the short tail
$\prod_{j<s_i}(x_{q_i}+Dj)$ remains.

Build the interval product tree whose node $[a,b)$ stores
$G_{[a,b)}(X)=\prod_{a\le j<b}(X+Dj)$. Decompose each $[0,s_i)$ into
its canonical tree nodes. There is at most one selected node at each
depth. Assign $x_{q_i}$ to every such node, then batch-evaluate each
node polynomial at its assigned points by monic remainder trees.
At any depth the sum of node degrees is at most $\ell$, and the total
number of assigned points is at most $v$. That depth therefore costs
$\widetilde O(\ell+v)$; the logarithmic number of depths is absorbed
by the displayed bound. Multiplying each query's node values and its
full-block prefix finishes the exact output. All construction and the
variable tails are included.

All divisions in the evaluation machinery are by monic polynomials.
Neither $D$ nor any progression factor must be a unit. Zero residues
therefore pose no correctness problem. The exact prefix outputs can be
gcd-tested, with a proper factor accepted if found; a gcd equal to $N$
remains an exact output rather than an assumed factor. The factoring
application's thin-band member has proper gcd $p$ by its separate theorem.

The benefit is sharing an entire declared prefix family with the original
answers preserved. It does not make the single-prefix cost polynomial in
$\log L$, share different progressions for free, or prepay later changes
to $r,D,L$.

An optional public guard handles arbitrarily long supplied cutoffs before
choosing the active $L$. Charge the full input bit length $I$ and a scan of
all queries. A proper $\gcd(D,N)$ is already a factor; if $D=0$ in $R$,
the answers are $r^{k_i}$, acquired by binary powering in $O(I)$ ring
operations. Otherwise $D$ is a unit. Compute the canonical first zero
index $j_0=-rD^{-1}\bmod N$: every $k_i>j_0$ has exact answer zero.
Only lengths $k_i\le j_0$ remain, so their fixed maximum satisfies
$L\le N-1$, and their literal factors are nonzero modulo $N$.
The inverse, comparisons, discarded-query outputs and full scan are paid;
the additional bit charge is $O(I\,\mathrm{poly}(n))$. This optional
factor-or-all-values preprocessing is separate from the more general
monic compiler, which also computes zero and nonunit cases correctly.

## 5. The remaining aggregate-norm test

The next concrete test is aggregate acquisition without all branch values,
including the ragged tail. Here $D$ denotes the original progression step.
For a unit $D$, arbitrary $r\in R$, and $L=dm+t$ with $0\le t<d$, choose
unit $d$ and put

$$
 U=Dd,\qquad
 A_{r,D,d}(X)=\prod_{s=0}^{d-1}\bigl(X-(r+Ds)U^{-1}\bigr).
$$

Partitioning the first $dm$ indices by their residue modulo $d$ proves
the exact closed update

$$
 \boxed{\quad
 P_{r,D}(L)=
 U^{md}\,\mathrm{Res}(A_{r,D,d},Q_m)\,
 P_{r+Ddm,D}(t).
 \quad}
$$

Indeed the factor belonging to $s,j$ is
$r+D(s+dj)=U((r+Ds)U^{-1}+j)$. Multiplying first over $j<m$ and then
over $s<d$ gives the displayed, correctly ordered resultant. The original
remaining indices are exactly the shifted tail. The special odd batch
uses $r=1,D=2$; the recursive family must also retain other starting points.

[ProgressionPrefixBlocks.lean](../formalization/Wimmelbilder/ProgressionPrefixBlocks.lean)
checks the actual residue-class partition and its shifted tail. Its
[scope](progression-prefix-blocks-formalization.md) leaves the unit
normalization, resultant identity and acquisition cost ordinary.

For $L\ge4$, choose the largest power of two $d\le\sqrt L$.
It is a unit modulo odd $N$, satisfies $d>\sqrt L/2$, and leaves
$t<d\le\sqrt L$. Apply the same update to the shifted tail; lengths
below four are direct products. There is only one recursive tail per
level, with depth $O(\log\log(L+4))$. All starts, lengths, unit inverses
and powers are public and computed with paid arithmetic. The guard in
Section 4 permits $L<N$, so their bit lengths remain $O(n)$.

This is a finite reduction to **shifted norm acquisition**, not an
acquisition algorithm for those norms. A public primitive returning the
exact $U^{md}\mathrm{Res}(A_{r,D,d},Q_m)$ or a verified proper factor,
with a proved uniform conditional polynomial mean bound at every reached $r,D,L$,
would close the product recursion. Conditional expectation sums that
uniform bound over its logarithmic number of levels; no independence of
individual query costs is needed. Such a bound and public construction
remain unproved, and are obligations for the unconditional endpoint.
In particular, initializing the norm-family entries or coefficient lists
is not free. The completed explicit batch still has the established block
cost. No numerical work is reported.
