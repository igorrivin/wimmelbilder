# Tangent–secant collars with a fully charged Fourier grid

The [quadratic polygon constructor](gaussian-mask-quadratic-acquisition.md)
prices a supplied bounded rational polygon with a quadratic phase. It
therefore permits a public refinement of the
[dyadic product-band control](dyadic-product-band-control.md). With a
supplied positive integer $K$, the construction below uses $O(nK)$
polygons and retains only product defects of magnitude at most
$N/(4K^2)$. A complete, smaller Fourier grid then reads the original
target count in

$$
              O\bigl((K+N/K)\,\mathrm{poly}(n+\log(K+1))\bigr)
$$

bit work. All polygons and all grid entries are charged. Optimizing this
displayed bound gives $\sqrt N\,\mathrm{poly}(n)$ work, not a polynomial
bound in the input length or an improved global factoring bound. These
are ordinary arithmetic and acquisition arguments; no implementation or
new Lean complexity theorem is asserted.

The subsequent [candidate readout](collar-candidate-readout.md) uses these
same pieces without their Fourier grid. Exact lattice counts support
enumeration or sampling in $O((K+M)\,\mathrm{poly}(n+\log(K+1)))$ work,
where $M$ is the retained point count. Its divisor-window bound gives
$N^{1/3+o(1)}$ work. The list-by-grid calculation below remains the bound
for the Fourier implementation, rather than the best use of this family.

## 1. A disjoint public family

Let $N=pq$ for distinct odd primes $p<q$, let $n$ be the bit length of
$N$, and put $T=2^n>N$. Supply an integer interval
$I\subseteq[2,\lfloor\sqrt N\rfloor]$ and an integer $K\ge1$. The
desired count is

$$
 C_N(I)=\#\{(P,Q):P\in I\text{ odd},\ 0\le Q<T,\ PQ=N\}
       =[p\in I].
$$

Empty intervals have count zero. For every dyadic band $[A,2A)$ meeting
$I$, and every $j=0,\ldots,K-1$, put

$$
 a=A\left(1+\frac jK\right),\qquad
 b=A\left(1+\frac{j+1}K\right),\qquad c=\frac{a+b}{2}.
$$

Assign to this bin exactly the integer source range

$$
             P\in I\cap[\lceil a\rceil,\lceil b\rceil-1].
$$

Thus an integer on a bin boundary belongs only to the following bin.
The bins also agree with the half-open dyadic bands at their common
endpoints. Empty source ranges, or ranges containing no odd integer,
may be discarded. There is no duplicate-boundary correction.

Define the tangent and secant affine functions

$$
 L_c(P)=\frac{N(2c-P)}{c^2},\qquad
 U_{a,b}(P)=\frac{N(a+b-P)}{ab}.
$$

The bin's retained integer points satisfy its assigned source range,
$P$ odd, $1\le Q<T$, and

$$
                       L_c(P)\le Q\le U_{a,b}(P).
$$

After substituting $P=2u+1$, these are bounded rational polygons with a
constant number of linear inequalities. Clearing their positive
denominators gives coefficients with $O(n+\log(K+1))$ bits. Single-row,
lower-dimensional, and empty integer pieces cause no change to the
polygon acquisition statement. Let $\mathcal C_K$ be their disjoint
union and let $B\le O(nK)$ be the number of retained descriptors.
Constructing the list, checking the integer source ranges, and preparing
all coefficients costs $O(nK\,\mathrm{poly}(n+\log(K+1)))$. In
particular, a numerically large $K$ is paid even if many bins are empty.

## 2. Exact defect bounds

For $a\le P\le b$, direct algebra gives

$$
 P L_c(P)-N=-\frac{N(P-c)^2}{c^2},\qquad
 P U_{a,b}(P)-N=\frac{N(P-a)(b-P)}{ab}.
$$

Consequently $L_c(P)\le N/P\le U_{a,b}(P)$. Every original target pair
belongs to its unique bin and is retained. Conversely, since
$b-a=A/K$, $c\ge A$ and $ab\ge A^2$, every retained pair satisfies

$$
                    |PQ-N|\le H,\qquad H=\frac{N}{4K^2}.
$$

Indeed $|P-c|\le(b-a)/2$ and
$(P-a)(b-P)\le(b-a)^2/4$. This bound includes tangent equality, secant
equality, integer-valued endpoints and the case $K=1$.

The original box minus $\mathcal C_K$ therefore has target coefficient
zero. Its exponential sum is a valid zero-mean control on the continuous
circle, or on the original grid whose modulus exceeds $N$ and every
original product. This does **not** give that removed region zero mean
on the smaller grid used next. The algorithm evaluates the retained
region directly there.

## 3. A small target grid, with strict no-alias guard

Choose the least power of two $M\ge1$ such that

$$
                              M>H.
$$

It is computed exactly by the integer comparison $4K^2M>N$. Strictness
matters when $H$ is an integer. It satisfies

$$
 M\le\max\{1,2H\}\le1+\frac{N}{2K^2}.
$$

For $e(t)=\exp(2\pi it)$, define the actual retained sum

$$
 F_K(t)=\sum_{(P,Q)\in\mathcal C_K}e\bigl(t(PQ-N)\bigr).
$$

Finite character orthogonality gives

$$
 \frac1M\sum_{\tau=0}^{M-1}F_K(\tau/M)
   =\#\{(P,Q)\in\mathcal C_K:M\mid PQ-N\}
   =C_N(I).
$$

The last equality uses the integer defect bound and $M>H$. It does not
require $M>N$: a nonzero multiple of $M$ has magnitude at least $M$.
Different nonzero defects may alias if $M\le2H$, but none aliases with
zero, which is the only coefficient requested here. Choosing $M>2H$
instead is a conservative alternative with the same asymptotic cost.
When $H<1$, the choice is $M=1$ and every retained integer point already
has product $N$.

The sloped, clipped $Q$ ranges do not retain the original full-period
identities for the first $n$ Fourier packets. The equality above uses a
complete grid for the new support; it does not reuse those old zero
packets or assume an acquired butterfly representation.

## 4. Precision and total work

If $B=0$, return zero. Otherwise evaluate each polygon, at each of the
$M$ frequencies, with phase $\tau(PQ-N)/M$ and absolute complex error
at most $1/(8B)$. The target phase is included in the quadratic query.
All phase and polygon data have $O(n+\log(K+1))$ bits, and the requested
absolute precision has $O(\log(B+1))$ bits.

Each computed $F_K(\tau/M)$ then has error at most $1/8$. Averaging
does not multiply that error by $M$, so the real part of the computed
grid average is within $1/8$ of the integer $C_N(I)$. Nearest-integer
rounding returns the exact count. Dyadic approximations can be accumulated
and divided by the power of two $M$ exactly; the running sum and counters
use $\mathrm{poly}(n+\log(K+1))$ bits. In particular, the grid's
numerical size is charged through its loop count, not hidden in a
precision convention.

The per-entry constructor has polynomial bit cost in the displayed
input lengths and precision. Therefore list construction, all $BM$
entries, summation and rounding together cost

$$
 \begin{aligned}
 O\bigl(nK(1+M)\,\mathrm{poly}(n+\log(K+1))\bigr)
 & =O\bigl((K+N/K)\,\mathrm{poly}(n+\log(K+1))\bigr).
 \end{aligned}
$$

For polynomially sized $K$, this is a genuine reduction in the required
grid width by a quadratic factor in $K$, paid by a linear increase in
the number of polygons. Taking $K$ of order $\sqrt N$ yields the stated
$\sqrt N\,\mathrm{poly}(n)$ count bound; applying it to $O(n)$ ordinary
bisection queries has the same form of bound. This establishes the
construction/readout tradeoff for this explicit family. It does not
bound other shared polygon representations, nor does it supply the
polynomial-in-$n$ joint Fourier acquisition sought in the critical path.
