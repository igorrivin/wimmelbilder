# Acquiring aligned packets through common interval preimages

The three-band construction in
[odd-mask product alignment, Section 7](odd-mask-product-alignment.md#7-an-explicit-union-family-outside-the-four-interval-scales)
extends to arbitrary supplied query intervals. Its purpose here is to
acquire actual compact masks for the
[auxiliary refinement interface](auxiliary-full-partition-refinement.md),
with all endpoints paid. No useful local-readout probability is inferred.

## 1. Exact interval preimages

Put $K=2^n$, $P=K/2$, and let $a$ be an odd positive integer with
$a<K$. In odd indices, physical multiplication by $a$ is

$$
 f_a(v)=av+c_a\pmod P,\qquad c_a=(a-1)/2,\qquad 0\le v<P.
$$

For an integer interval $[s,t)\subseteq[0,P)$, its exact preimage is

$$
 f_a^{-1}([s,t))=
 \bigcup_{j=0}^{a-1}
 \left[
 \left\lceil\frac{s+jP-c_a}{a}\right\rceil,
 \left\lceil\frac{t+jP-c_a}{a}\right\rceil
 \right)\cap[0,P).
$$

Indeed, $0\le av+c_a<aP$. Its quotient upon division by $P$ is one
of these $j$, and the displayed bounds are precisely
$s+jP\le av+c_a<t+jP$. This is an equality of integer sets;
the ceiling applies also to a negative first numerator. Discard empty
pieces and merge adjacent pieces if desired. A normalized union of $r$
intervals has at most $ra$ preimage intervals.

For fixed $a$, this takes $O(ra(n+1)^2)$ schoolbook endpoint work,
plus paid normalization. The bound depends on the numerical value $a$,
not merely on its bit length. Choosing small public multipliers therefore
gives polynomial acquisition; an arbitrary $n$-bit multiplier does not
inherit that conclusion.

## 2. Two preimages give an acquired alignment and its value

Let $a,b$ be such odd multipliers, and let $W$ be a supplied union of
$r$ odd-index intervals, interpreted as a set of physical odd residues.
Use actual multiplicative preimages on that residue domain:

$$
 U=a^{-1}W,\qquad V=b^{-1}W,\qquad
 \beta=b^{-1}a\pmod K.
$$

Then $\beta U=V$. For if $ax\in W$ and $y=b^{-1}ax$, then $by=ax\in W$;
the converse follows by the inverse bijection. The preceding compiler
acquires both masks with at most $r(a+b)$ intervals. Their endpoints
therefore add at most $2r(a+b)$ cuts to a common full partition. Original
safe query labels are preserved; the actual cell count grows by this
additive bound.

There is a direct common-coordinate formula for the diagonal's value:

$$
 \kappa_N(U,V)
 =\#\{z\in W:z^2=abN\pmod K\}\pmod2.
$$

To prove it, send a counted pair $(x,y)$ to $(z_1,z_2)=(ax,by)$.
This is a bijection onto pairs in $W\times W$ satisfying
$z_1z_2=abN\pmod K$. Swapping the two coordinates pairs every off-diagonal
solution; only $(z,z)$ remains in parity. The complete modular root set
and its membership in the acquired intervals give the right-hand side.
No factorization of $N$, $a$, $b$, or $ab$ is needed.

For two supplied masks $W_i,W_j$ with the same $a,b$, the paired
rectangles

$$
 (a^{-1}W_i)\otimes(b^{-1}W_j)
 +(a^{-1}W_j)\otimes(b^{-1}W_i)
$$

have value zero by the same swap. This is a same-scale polar;
the statement makes no inference about polars from different multipliers.
All scalar values receive the usual full-row correction when singleton
coordinates are projected out.

## 3. Sharing across a supplied prefix family

Suppose all $W_i$ are unions of one common partition with $e$ distinct
endpoints. Preimage boundary locations depend only on those endpoints,
the multiplier and the band index $j$. Thus all masks at once require
$O(e(a+b))$ distinct auxiliary endpoints, after clipping and deduplication.
Their exponential number of possible unions requires no separate endpoint
lists: the component representation already retains all unions of the
shared cells. Individual supplied target descriptions and any requested
outputs remain charged.

For polynomial $e,a,b$, this acquires a polynomial-size alignment family
and the existing shared readout can evaluate its complete local relation
space. It does not establish that this space distinguishes the original
factor-prefix candidates. In particular, the root parity counts the full
modular rectangle; the coordinate swap can pair an actual factor pair
with another modular pair outside the original safe rectangle.
That extra contribution cannot be dropped when interpreting the readout.

The next numerical protocol uses the already specified case $a=3,b=1$
with $W$ chosen from the actual safe source and cofactor query masks.
This tests their effect on original local relations, extending the earlier
mask-acquisition construction. A broader prospective choice can take
small $a,b$ and a public interval intersecting the ordinary ranges
$aA$ and $bB$ of a safe query. Compact acquisition is proved above;
useful mean mass removal remains a separate arithmetic requirement.
