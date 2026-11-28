# Products of huge odd masks and exact odd-cardinality alignment

The product of every odd residue in a supplied interval union modulo $2^k$ can be acquired in time polynomial in $k$ and the number of interval pieces, without visiting its individual points. This yields a complete polynomial procedure for exact scale alignment of two interval unions of the same **odd** cardinality: compute one candidate from their products, then verify its image by floor sums.

This is a constructive ordinary proof, with no implementation or numerical run reported here. [OddMaskAlignment.lean](../formalization/Wimmelbilder/OddMaskAlignment.lean) separately checks product covariance, the inverse-exponent decoder and the final candidate-verification criterion; it does not formalize the product-acquisition algorithm below.

## 1. Statements and representation

Let $M=2^k$, $P=2^{k-1}$ and $k\ge1$. A mask is a disjoint union of $r$ half-open odd-index intervals $[l,h)\subseteq[0,P)$; index $j$ denotes the physical odd residue $2j+1$. Cyclic intervals may first be split at zero. Endpoints and residues have $O(k)$ bits.

Write

$$
 \Pi(A)=\prod_{x\in A}x\pmod {2^k}.
$$

**Product-acquisition theorem.** This value can be computed with $O((r+1)k^2)$ multiplications of $O(k)$-bit integers, together with modular additions, shifts, comparisons and odd-denominator inversions within the same coarse bit bound. A schoolbook bound is $O((r+1)k^4)$ bit work and $O(k^2+rk)$ bits of storage, including the supplied endpoint representation. The empty product is one. For $k=1$ every product is one and no series is needed.

**Alignment theorem.** If masks $A,B$ have equal odd cardinality $L$, put

$$
 R=\Pi(B)\Pi(A)^{-1}\pmod M,
 \qquad e=L^{-1}\pmod P,
 \qquad c=R^e\pmod M.
$$

For $k\ge2$, an exact alignment exists if and only if this particular candidate satisfies $cA=B$; if it does, it is the unique alignment. For $k=1$, the only odd-cardinality mask is the full one-point mask, with unique scale one.

With $r_A,r_B$ supplied interval pieces, product acquisition and exact image verification together have the coarse bit bound

$$
 O\big((r_A+r_B+1)k^4+r_A r_B k^3\big).
$$

This bound depends on the succinct input size, not on $L$, which may be exponentially large in $k$. It concerns exact alignment of the supplied masks, not a general inverse-rectangle count or factorization algorithm.

## 2. Finite logarithm and exponential arithmetic

Every odd integer can be written with a separate sign and a factor in $1+4\mathbb Z_2$:

$$
 4u+1=1+4u,\qquad
 4u+3=-\bigl(1+4(-u-1)\bigr).
$$

The standard $2$-adic logarithm and exponential are inverse homomorphisms between $1+4\mathbb Z_2$ and $4\mathbb Z_2$. A reference for this fact is [Keith Conrad, *Infinite Series in p-adic Fields*, Section 8, Theorem 8.13](https://kconrad.math.uconn.edu/blurbs/gradnumthy/infseriespadic.pdf). The finite truncations, signed power sums and precision budgets used here are established explicitly below.

For any integer $t$, the $i$th logarithm term has valuation

$$
 v_2\!\left(\frac{(4t)^i}{i}\right)
 \ge 2i-v_2(i)\ge i+1\quad(i\ge1).
$$

For $z\in4\mathbb Z_2$, the $i$th exponential term similarly satisfies

$$
 v_2\!\left(\frac{z^i}{i!}\right)
 \ge 2i-v_2(i!)\ge i+1\quad(i\ge1).
$$

Thus, modulo $2^k$, it suffices to use

$$
 \log(1+4t)=\sum_{i=1}^{k-1}(-1)^{i+1}\frac{4^i t^i}{i},
 \qquad
 \exp(z)=\sum_{i=0}^{k-1}\frac{z^i}{i!}.
$$

These are congruences in the ring of rationals with odd denominators after cancelling powers of two. They are not ordinary real-valued approximations. Summing the log congruence over arbitrarily many mask points does not lose precision: a sum of multiples of $2^k$ is still a multiple of $2^k$.

For a direct formal-series justification of the identities, put $E(Y)=\sum Y^i/i!$ and $L(X)=\sum_{i\ge1}(-1)^{i+1}X^i/i$ over $\mathbb Q$. The binomial formula gives $E(U+V)=E(U)E(V)$. Formal differentiation gives $(1+X)(E(L(X)))'=E(L(X))$ and constant term one; its coefficient recurrence forces $E(L(X))=1+X$. The inverse composition follows because $E(Y)-1$ has linear coefficient one. These are formal power-series arguments, not an inference that an arbitrary $2$-adic differentiable function with zero derivative is constant.

Evaluation on arguments divisible by four is justified at every finite precision. A degree-$d$ term in the compositions has denominator valuation at most $d-1$: for $E\circ L$, use $v_2(i!)\le i-1$ and $v_2(j)\le j-1$ on its $i$ inner factors; for $L\circ(E-1)$ use the analogous factorial bounds. After substitution its valuation is at least $2d-(d-1)=d+1$. Terms of degree at least $k$ therefore vanish modulo $2^k$. This supplies a finite interpretation of the formal identities at the precision used here.

## 3. Aggregate the logarithm through signed power sums

For one odd-index interval $[l,h)$, split its indices by parity. The even indices are $j=2u$ with

$$
 u\in[\lceil l/2\rceil,\lceil h/2\rceil),
$$

and the odd indices are $j=2u+1$ with

$$
 u\in[\lfloor l/2\rfloor,\lfloor h/2\rfloor).
$$

The first group contributes $t=u$, the second contributes $t=-u-1$ and one negative sign per point. Let

$$
 S_i(n)=\sum_{u=0}^{n-1}u^i,\qquad S_0(n)=n.
$$

The interval's contribution to $T_i=\sum t^i$ is exactly

$$
 S_i(\lceil h/2\rceil)-S_i(\lceil l/2\rceil)
 +(-1)^i\bigl(S_i(\lfloor h/2\rfloor+1)
                  -S_i(\lfloor l/2\rfloor+1)\bigr).
$$

Accumulate these contributions modulo $2^k$ over the $r$ pieces. The sign exponent is

$$
 \sigma=\sum_{[l,h)}\bigl(\lfloor h/2\rfloor-\lfloor l/2\rfloor\bigr)\pmod2.
$$

The aggregate log is

$$
 z=\sum_{i=1}^{k-1}(-1)^{i+1}\frac{4^i}{i}T_i\pmod {2^k}.
$$

To compute a coefficient, write $i=2^d u$ with $u$ odd. Use $2^{2i-d}u^{-1}$ at the required modular precision; if $2i-d\ge k$, that entire term is zero. In particular $z$ is divisible by four. There is no division by a nonunit in this coefficient computation.

Finally,

$$
                    \Pi(A)=(-1)^\sigma\exp(z)\pmod {2^k}.
$$

All huge cardinality dependence has been reduced to power sums evaluated at the interval endpoints.

A useful equivalent implementation is to compute prefix products
$F(J)=\prod_{0\le j<J}(2j+1)$ and obtain an interval product as
$F(h)F(l)^{-1}$. For $J=2t$, the sign is $(-1)^t$ and, for $i\ge1$,

$$
 T_i=S_i(t)+(-1)^i S_i(t+1)
     =(1+(-1)^i)S_i(t)+(-1)^i t^i.
$$

Thus odd log degrees use only $-t^i$; even degrees use $2S_i(t)+t^i$.
Also $F(2t+1)=F(2t)(4t+1)$. One power-sum sequence per prefix endpoint
suffices, and sums are needed only up to the largest even degree, if any, satisfying
$2i-v_2(i)<k$. The triangular recurrence below may still compute the earlier
odd sums needed to reach that degree. This reduces constants without changing
the stated coarse polynomial bound or requiring pointwise multiplication.

## 4. Power sums without huge exact powers

The exact telescoping identity

$$
 (j+1)S_j(n)=n^{j+1}
            -\sum_{i=0}^{j-1}\binom{j+1}{i}S_i(n)
$$

computes the sums in increasing order. Its even divisions require extra precision; simply retaining $k$ bits at every step would be incorrect.

Start with

$$
 K_*=k+v_2(k!),\qquad
 K_{-1}=K_*,\qquad
 K_j=K_*-v_2((j+1)!)\quad(0\le j\le k-1).
$$

Then $k\le K_j\le K_*<2k$. At step $j$, all earlier sums are known to at least $K_{j-1}$ bits. Form the right side modulo $2^{K_{j-1}}$. Writing $j+1=2^d u$ with $u$ odd, its canonical residue is divisible by $2^d$. Divide that residue by $2^d$, then multiply by $u^{-1}$ modulo $2^{K_j}$, where $K_j=K_{j-1}-d$. This recovers $S_j(n)$ at the claimed precision.

The general rule is: if an integral $2$-adic value is known modulo $2^K$ and divisible by $2^d$, its quotient is known modulo $2^{K-d}$, not modulo $2^K$. Odd division preserves precision. The recurrence accounts for every such loss, and its final loss is exactly $v_2(k!)$.

Generate $n,n^2,\ldots,n^k$ by modular multiplication at precision $K_*$; no exact $n^k$ is stored. Generate one binomial row at a time by Pascal's recurrence. Binomial coefficients have at most $k+1$ bits; storing an entire triangular table is unnecessary. The stored sums, current binomial row and aggregate $T_i$ vector each need $O(k^2)$ bits. Each endpoint evaluation has $O(k^2)$ products on $O(k)$-bit words. Processing the endpoint evaluations sequentially gives the asserted space bound.

## 5. Exponential precision, also without illegal division

Let $z_0\in[0,2^k)$ be the acquired log residue. It is divisible by four. Using this representative is sufficient: if the exact log differs by $\delta\in2^k\mathbb Z_2$, then $\exp(\delta)\equiv1\pmod{2^k}$, so the homomorphism identity gives $\exp(z_0+\delta)\equiv\exp(z_0)$.

Compute $E_i=z_0^i/i!$ by

$$
 E_0=1,\qquad E_i=E_{i-1}z_0/i.
$$

Start at precision $H_*=k+v_2((k-1)!)$ and retain
$H_i=H_*-v_2(i!)$ bits after step $i$. Multiply by the exact representative $z_0$, divide the known power of two in $i$, and invert its odd part at the remaining precision. Every $H_i$ for $i\le k-1$ is at least $k$. Summing these terms modulo $2^k$ therefore yields the required exponential. One must not compute $z_0^i$ at only $k$ bits and then divide by the even part of $i!$.

Odd inverses can be acquired by Newton lifting. The power sums dominate the coarse $O((r+1)k^4)$ schoolbook bound. Computing $v_2(k!)$ uses $\sum_{s\ge1}\lfloor k/2^s\rfloor$, so no factorial of growing bit length is materialized.

## 6. Decode and verify the unique odd-cardinality alignment

If $cA=B$, multiplication by $c$ permutes the $L$ source elements into the target and hence

$$
                       \Pi(B)=c^L\Pi(A).
$$

All these products are odd units. The unit group's exponent divides $P=2^{k-1}$. Since $L$ is odd, obtain $e$ with $Le\equiv1\pmod P$. Raising the product ratio to $e$ recovers any possible aligning scale. This proves uniqueness as well as the candidate formula. It does **not** say that equal product statistics guarantee alignment: the candidate must still be verified.

For verification, the odd-index map is

$$
                 j\longmapsto cj+(c-1)/2\pmod P.
$$

For every source/target interval pair, count indices whose affine residue lies in the target using the exact [modular progression floor-sum counter](carry-interval-counts.md). Sum these disjoint counts. The candidate aligns the masks exactly if this sum is $L$: its image has cardinality $L$, as does $B$, so full intersection implies equality. There are $r_A r_B$ interval-pair counts. A coarse Euclidean floor-sum bound is $O(k)$ divisions on $O(k)$-bit integers per pair, giving $O(r_A r_B k^3)$ schoolbook bit work.

Computing $e$, inverting the product and modular powering take polynomial work as well; the exponent $e$ has only $O(k)$ bits. All branches are deterministic. No density assumption, favorable seed or enumeration of possible point images is required for this exact odd-cardinality alignment problem.

The even-cardinality case remains outside this decoder: $c\mapsto c^L$ can have a nontrivial kernel. Partial root blocks, unions with even cardinality and acquisition of sufficient relations to resolve the factor-prefix queries still require separate arguments. No general factorization success or expected-work theorem follows merely from this mask-product and alignment result.

## 7. An explicit union family outside the four interval scales

The union extension is not limited to singleton or co-singleton exceptions.
For $k\ge4$, let $P=2^{k-1}$, set $L=P/4+1$, and take the target odd-index
interval $B=[0,L)$. Define

$$
 A=\bigcup_{q=0}^2
 \left[
   \left\lceil\frac{qP-1}{3}\right\rceil,
   \left\lceil\frac{qP+L-1}{3}\right\rceil
 \right)\cap[0,P).
$$

These are precisely the preimages of $B$ under $j\mapsto3j+1\pmod P$:
the three ordinary bands are obtained from
$qP\le3j+1<qP+L$. For $0\le j<P$, only $q=0,1,2$ can occur.
All three intervals are nonempty and separated when $P\ge8$: their
unrounded lengths are $(P/4+1)/3\ge1$, and the gap between successive
unrounded endpoints is $(3P/4-1)/3>1$; the first lower endpoint clips to
zero and the last upper endpoint is exactly $3P/4<P$.

Since three is odd, this affine map is a permutation modulo $P$.
Consequently $|A|=|B|=P/4+1$ is odd, and the corresponding physical
multiplicative scale is $c=3\pmod{2^k}$. It is outside
$\{1,-1,1+P,P-1\}$ for $k\ge4$. The odd-cardinality theorem proves
that it is the unique alignment.

At widths 2048 and 4096 these masks still have only three and one interval
pieces respectively, while containing exponentially many points. This is
a fully specified prospective validation family; no run is reported here.
A future producer can receive only the masks, with the known scale three
reserved for the independent audit. It tests the union-alignment construction,
not a factorization readout.
