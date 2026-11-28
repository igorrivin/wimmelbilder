# A global selector exposes a low-cell congruence relation

Retaining the physical half selector and an independent affine half-selector genuinely changes the low query cells. One explicit large multiplier exposes divisibility by three, and permits an actual low-to-low aligned rectangle at the maximal-order scale $3$. This defeats the interval-coarse mechanism of the [patched-family obstruction](patched-half-turn-low-return-obstruction.md).

The row's arithmetic meaning is a congruence zero when $3\nmid N$. It does not by itself read an original whole prefix rectangle. A separately declared congruence filter removes roughly one third of previously unfiltered candidates, but repeating the same filter gives no further decrease. No numerical observations or general progress law are asserted.

## 1. One affine carry realizes divisibility by three

Let $K=2Q$, where $Q\ge8$ is a power of two. For odd $0<y<Q$ define

$$
                 R_{a,b}(y)=\left\lfloor\frac{ay+b}{Q}\right\rfloor\bmod2.
$$

The following public parameters use only $O(\log K)$ bits:

$$
\begin{array}{c|c|c|c}
 Q\bmod3&a&b&R_{a,b}(y)\\ \hline
 2&(Q+1)/3&(Q-2)/3&[3\mid y]\\
 1&(2Q+1)/3&(Q-1)/3&1+[3\mid y].
\end{array}
$$

Both slopes are positive odd integers. In the first case,

$$
 \frac{ay+b}{Q}=\frac{y+1}{3}+\frac{y-2}{3Q},
$$

and in the second,

$$
 \frac{ay+b}{Q}=\frac{2y+1}{3}+\frac{y-1}{3Q}.
$$

Checking the three possible odd residues $y\bmod6$ proves the table, with the displayed correction terms preventing endpoint ambiguity. For the first formula $-1/(3Q)\le(y-2)/(3Q)<1/3$; for the second $0\le(y-1)/(3Q)<1/3$.

Let $H(x)=[x<Q]$ on odd residues modulo $K$, and

$$
 G(x)=[(ax+b)\bmod K<Q].
$$

Both are complement selectors under $x\mapsto x+Q$. Their binary sum is periodic modulo $Q$, and its restriction to the lower sheet is exactly $R_{a,b}$. Thus a full paired interval partition refined by **both** $H$ and $G$ has at most four atoms per paired cell and contains the low divisibility-three mask. Every original interval query remains a union of actual atoms. Membership and all counts/declared-scale overlaps remain fixed-dimensional modular-band problems.

This is a new coarse modular mask; it is not merely another choice of outside patch. Consecutive odd points in its divisible class have spacing six, which is precisely where the old interval low-return argument ceases to apply.

## 2. Public scalable geometry for a localized aligned row

Let $N$ be odd with $3\nmid N$, put

$$
 u=\lfloor\sqrt{N/3}\rfloor\ge256,
 \quad l=\lceil3u/4\rceil,
 \quad r=\lfloor5u/4\rfloor,
 \quad R=\lfloor3u/2\rfloor-1.
$$

Then $3u^2<N<3(u+1)^2$. The interval $[l,R]$ has ratio less than two and lies below $\sqrt N$. Split it after $r$. The lower child's safe window is

$$
                   B=[\lceil N/r\rceil,\lfloor N/l\rfloor]
                       \cap\{\text{odd integers}\}.
$$

Keep this original safe query, together with the other child and their count-one promise when the true smaller factor is in the parent interval. Insert the constant number of extra public boundaries needed for

$$
 I=[u-8,r]\cap\{\text{odd integers}\},\qquad J=3I.
$$

Both legs are inside the lower child's original query rectangle. Indeed $u-8\ge l$ and

$$
                    3(u-8)r>N,\qquad 3rl<N.
$$

For example the first follows from
$3(u-8)r\ge(15/4)u^2-33u+24>3(u+1)^2$ at $u\ge256$; the second follows from
$3rl\le(45/16)u^2+(15/4)u<3u^2$.
Thus $3I\subseteq B$ exactly, including the rounded endpoints.

Take a dyadic $K>N$ and $Q=K/2$. Both legs are below $Q$, since $3r\le15u/4<Q$. The hull of $J$ is an ordinary interval, and its divisible-by-three part is exactly $J$. The preceding selector therefore makes $I$ and $J$ actual cell unions using only a fixed number of base boundaries and one global affine predicate in addition to $H$.

Multiplication by $3$ sends $I$ exactly to $J$ with no wrap. Accordingly

$$
                     D_{I,J}=1_I\otimes1_J
$$

is an actual scale-three diagonal row. Its value is acquired from the at-most-four roots of $3x^2=N\pmod K$ with membership in $I$. It is zero here: the entire original safe rectangle has products in $(0,2N)$, so congruence to $N\pmod K$ forces actual product $N$; a product with its second leg in $3I$ is divisible by three.

No numerical enumeration of $I$ is needed. Public endpoints, the affine selector, exact image equality and the root value give a polynomially acquired row. Scale $3$ has order $2^{n-2}$ modulo $K=2^n$, so this is not confined to the small-order scale families excluded earlier.

## 3. The row breaks a prior dual but not the whole query ambiguity

Write $a_0,b_0$ for the first and last odd points of $I$. Then

$$
 a_0\le u-7,\qquad b_0\ge r-1.
$$

The ordinary hull of $I\times J$ straddles $N$, even though the exact row has value zero. Thus a plain product-range test does not acquire this zero.

More explicitly, let

$$
 A=I\setminus3\mathbf Z,\qquad
 B_0=J,\qquad
 B_1=[3a_0,3b_0]\cap\{\text{odd integers not divisible by }3\}.
$$

All three masks are large actual fine cells in the inserted interval hulls. For $u\ge256$ their masses exceed the fixed cutoff $c=12$. Their extrema satisfy

$$
 \min A\le u-5,\quad \max A\ge r-3,\quad
 \min B_1\le3u-19,\quad \max B_1\ge3r-5.
$$

The same bounds, strengthened at the appropriate endpoint, hold for $B_0$. Hence both product hulls $A\times B_0$ and $A\times B_1$ straddle $N$. Write $d=\lfloor N/l\rfloor<4u+9$; all original low domains and the inserted hulls end by $d$. The lower outside nondivisible atom has span at least $Q-d-10>Q/2$ and mass at least $(Q-d)/3-2>12$, since $Q>3u^2/2$ and $u\ge256$. It and its half-turn partner supply the other triangle vertices. Every query minimum is at least $u-8$, so each bulk/query product span exceeds $(u-8)Q/2>2Q=K$. High-copy edges have a coordinate minimum greater than $Q$ and a nonsingleton other leg, so their product spans also exceed $K$. Thus all these edges evade the actual range-zero tests. The new base has only a fixed number of extra cuts; its small-star and kernel rows are all retained.

Form the actual triangle on $(A,B_0,O)$ plus its half-turn copy, using atom labels. It has signature one on the original lower-child safe query, annihilates the ordinary/half-turn/kernel baseline as before, but pairs to **one** with $D_{I,J}$. This gives an explicit coefficient witness that the new aligned row is not in that prior baseline span. The low-cell refinement has made an arithmetic change, not only a coordinate renaming.

There is also an exact limitation for this single row. Replace $B_0$ by $B_1$. The resulting paired triangle has the same original query signature and pairs to zero with $D_{I,J}$. Their sum is therefore a query-zero repair with packet pairing one. By the earlier [joint-image criterion](nine-seven-baseline-dual-separation.md), adding this one packet does not reduce the original local query relation space. This says nothing about all rows from the new full scale-three domain, other scales, or additional congruence equations.

## 4. What the corresponding sieve really gains

One may separately declare the stronger valid congruence rows

$$
             \kappa_N(A_i\cap3\mathbf Z,B_i)=0
$$

for each original safe source/window pair. Their correctness follows directly from the same no-wrap product argument when $3\nmid N$. These are not claimed to follow from the single diagonal $D_{I,J}$; they are an explicit arithmetic enrichment. If $3\mid N$, direct divisibility already verifies the factor three.

Under a true one-factor promise on an initially unfiltered odd interval of mass $M$, the enrichment excludes every multiple of three without excluding the factor. Its remaining mass is at most

$$
                  M-\lfloor M/3\rfloor=\lceil2M/3\rceil.
$$

In particular $M\ge12$ gives a reduction to at most $3M/4$. This filter has an exact compact carry representation and polynomially acquired count. It preserves every original interval query, although the surviving candidate set generally has nearly the same interval hull.

This is ordinary small-prime sieving in a new feature representation. It is not new factor information beyond the congruence. Once multiples of three have been removed, repeating it has zero progress. The other two residues remain possible, and retaining further independent prime filters changes the feature family and its paid complexity. No uniform reached-history drift, robust-hull gain, or polynomial factoring theorem follows from this single step.
