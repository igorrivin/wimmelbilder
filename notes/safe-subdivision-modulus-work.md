# Safe subdivision and the independent chart-work envelope

The smaller-modulus rule in [shared residual normalization, Section 2](shared-residual-normalization.md) already permits a safe rectangle to descend whenever its acquired integer product hull isolates the target. The present observation is a quantitative invariant for **disjoint safe interval subdivision followed by that rule**. It does not give a new inverse counter or a lower bound on actual chart execution, shared contraction, or factoring.

## 1. Exact source and window sizes

Let $N\ge15$ be odd and nonsquare (in particular, it may be a product of two distinct odd primes), let $S=\lfloor\sqrt N\rfloor$, and let the original source be an integer interval contained in $[2,S]$. Partition it into finitely many disjoint integer subintervals $[l_i,r_i]$. Empty odd masks may be omitted. Put

$$
 A_i=[l_i,r_i]\cap\{\text{odd integers}\},\qquad
 B_i=[\lceil N/r_i\rceil,\lfloor N/l_i\rfloor]
       \cap\{\text{odd integers}\},
 \qquad m_i=|A_i|.
$$

The source masks are disjoint and preserve the entire original source mask, so $\sum_i m_i=M_0$, its original odd mass. Product-range-zero strips supply the familiar exact safe-query decomposition; the subdivisions do not discard a candidate because it is unlikely to divide $N$.

If $m_i\ge2$, write $a_i<b_i$ for the actual odd source extrema. The reciprocal interval has length

$$
 \frac N{a_i}-\frac N{b_i}
   =\frac{N(b_i-a_i)}{a_i b_i}>b_i-a_i=2(m_i-1).
$$

All its integer points are in the rounded safe window. An interval of length greater than $2(m_i-1)$ contains at least $m_i-1$ odd integers, giving

$$
                              |B_i|\ge m_i-1.
$$

In particular the window is nonempty. Let $c_i,d_i$ be its actual odd extrema. Since $r_i\le S$ and $N>S^2$, one has $c_i>S$. Its actual integer product span therefore satisfies

$$
 W_i=b_i d_i-a_i c_i
     \ge c_i(b_i-a_i)>2S(m_i-1).
$$

These estimates use odd extrema, rather than even endpoint slack. Also $m_i-1\le S/2$, since the whole source lies in $[2,S]$.

For $m_i=1$ the window may be empty or contain one or more odd values if the physical interval includes even slack. No positive lower bound on its count or product span is used. The singleton was nevertheless acquired as a source piece. A zero-mass source contributes nothing and can be removed.

## 2. The actual chart-envelope invariant

At a nonempty rectangle, the existing generic chart bound at modulus $R_i=2^{w_i}$ is

$$
 L_i=\min\left\{
     2^{\lceil w_i/2\rceil-1},\ m_i,\ |B_i|
     \right\},\qquad w_i\ge1.
$$

This is the documented **upper-bound surrogate** for separate evaluation, not a count of actual acquired chart nodes. The corresponding earlier bit-work envelope is $O((L_i+1)w_i^3)$, with input-width and retained-lift costs charged separately. See [dyadic cancellation, Section 2](inverse-dyadic-cancellation.md) and [the normalizer acquisition bound](shared-residual-acquisition-bound.md).

Suppose either $R_i>W_i$, as after the strict product-span replacement, or $R_i>N$, as for a rectangle still at its unreduced original modulus. In the former case, for $m_i\ge2$,

$$
 R_i>2S(m_i-1)\ge4(m_i-1)^2.
$$

In the latter case, $\sqrt{R_i}/2>S/2\ge m_i-1$. Thus in both cases

$$
 2^{\lceil w_i/2\rceil-1}\ge \sqrt{R_i}/2>m_i-1.
$$

The chart cap is an integer, hence it is at least $m_i$. Together with the safe-window count, this proves $L_i\ge m_i-1$. A nonempty singleton has $1+L_i\ge1$ trivially. If a singleton window is empty, define its terminal surrogate as $L_i=0$; preparing and rejecting that piece still contributes the one unit in $1+L_i$.

Consequently every such subdivision obeys the pathwise identity/bound

$$
                  \boxed{\sum_i(1+L_i)\ge\sum_i m_i=M_0.}
$$

It holds for every choice of the cut positions, so averaging over random subdivisions cannot turn this **particular separate-leaf envelope** into a polynomial bound when $M_0$ is exponential in the input width. For $w_i\ge1$, its weighted sum $\sum_i(1+L_i)w_i^3$ is at least as large. This does not imply that actual execution needs that many nodes or that any arithmetic evaluator has that runtime lower bound.

The invariant does not charge a free unit for an unmaterialized exponentially large list. It says precisely that acquiring many small leaves, or retaining large independent chart envelopes on fewer leaves, leaves this proof-of-cost route large. Bulk elimination of many leaves by a genuinely shared arithmetic certificate is outside the surrogate and may escape it.

## 3. How many pieces does a target modulus require?

Suppose every nonsingleton piece has been normalized to some $R_i\le R$ with $R_i>W_i$. Then

$$
                  m_i<1+\frac{R}{2S}
$$

for nonsingletons, and the weak inequality holds for singletons. If $r$ is the number of nonempty source pieces, it follows that

$$
                     r\ge \frac{M_0}{1+R/(2S)}.
$$

This is an exact public-width bound. On a broad top-class interval, $M_0$ is of order $S$, and lowering the common retained modulus from order $N$ to order $N/2^j$ forces order $2^j$ pieces until the singleton regime. The assertion concerns that broad-mass regime; a clipped top class may have much smaller original mass. Unreduced leaves with modulus greater than $N$ do not qualify for a smaller common target $R$, and are not silently counted as having descended.

For additional clarity, take a top dyadic class with $L\le S<2L$, and pieces inside it. Then $N<4L^2$. For every nonsingleton reduced piece,

$$
 R_i>W_i>2S\ge2L,
$$

so its dyadic modulus is at least $4L$. Both original operands are smaller than $4L$: sources are at most $S<2L$, and windows are at most $\lfloor N/L\rfloor<4L$. Their modular projections therefore do not wrap. In this direct family, disjoint nonempty source intervals remain distinct literal masks, so projection alone does not create identical descriptor keys that cancel. This does not exclude subsequent transposition, new decomposition, mask grouping, or other shared identities.

## 4. The missing ingredient

Repeated endpoint tightening is separately constrained by the exact endpoint-trial-division identities in [product tightening](product-tightening-cost.md); removing such endpoints must be charged, rather than credited as a free change to $M_0$. The bound here is for the untrimmed disjoint safe-subdivision family, with any later tightening or new constraints recorded as additional operations.

A successful descent route must therefore improve something beyond this independent chart-envelope sum: acquire shared cancellations or complementary-lift relations, eliminate whole families by valued arithmetic rows, or prove a smaller terminal evaluation bound. The existing two-sheet identity exposes an input-dependent inverse lift-bit weight; it does not itself provide any of these gains. The invariant identifies the needed arithmetic improvement without asserting that such an improvement is impossible.
