# Removing square parts from private-shape coordinates

After the existing coordinate factorizations have been paid for,
repeated prime factors need not cause a private shape to be rejected.
Their square parts can be removed by a public unit scaling of its
saved root. This preserves the complete conditional root fiber and
decreases the coordinate sizes. It does not acquire the factorizations
for free or prove that the remaining parents have a useful source law.

The starting operation is Section 5.1 of the pinned
[multilevel manuscript](https://crypto.sjtu.edu.cn/factoring.pdf),
SHA-256
2b534eaf77fb2b9712018879059d8d4667c40c0a4adf2fff90efc22fb356cfc9.
Its actual coordinate map and recursive calls are recorded in
[the shape-call audit](shape-call-cache-occupancy.md).

## 1. The acquired coordinates and public correction

Let $N=pq$ for distinct odd primes. The source has a private unit
$H$, publishes $R=H^2\bmod N$, and computes its canonical lattice
vector, with the existing gcd handling and primitive division.
On a surviving branch it has nonzero integers $u,v$ satisfying

$$
 \gcd(u,v)=1,\qquad \gcd(uv,N)=1,\qquad
 u\equiv Rv\pmod N,\qquad
 |u|,|v|\le M:=\lceil\sqrt{2N}\rceil.
$$

The complete factorizations of $|u|,|v|$ are acquired by the two
existing smaller-input calls; the value one is handled directly.
From those lists compute

$$
 u=\epsilon_u a^2U,\qquad v=\epsilon_v b^2V,
 \qquad \epsilon_u,\epsilon_v\in\{1,-1\},
$$

where $a,b,U,V$ are positive integers and $U,V$ are squarefree.
Every prime in $U$ or $V$ is exactly a prime with odd valuation
in the corresponding original coordinate. The original primitive
condition gives $\gcd(U,V)=1$. All four integers are units modulo
$N$, because they divide the original unit coordinates.

Put $\epsilon=\epsilon_u\epsilon_v$ and compute the public unit
$c=ba^{-1}\bmod N$. The transformed saved root and public image are

$$
 H_0=cH,\qquad R_0=c^2R=\epsilon UV^{-1}\pmod N.
$$

Thus the actual new signed coordinates are $(\epsilon U,V)$ and
$H_0^2=\epsilon U/V\bmod N$. Both coordinate sizes, and their
squared Euclidean norm, do not increase. The original recursive
input caps are preserved. The new pair is a supplied short pair;
it is not asserted to be the canonical shortest vector for $R_0$.

All inversions use the extended Euclidean algorithm. Any proper
gcd encountered before reaching the unit branch is retained as a
factor exit; a failed unit condition never licenses an inverse.

## 2. The full conditional fiber survives

Condition on the entire public transcript before exposing a private
root: the pool, $R$, the coordinate pair, both factor lists, and
all auxiliary public coins and computation paths. These operations
depend on the current root only through $R$. Under the source's
private-root convention, $H$ remains uniform on all four roots of
$R$ modulo $N$.

Multiplication by the now-fixed public unit $c$ is the literal bijection

$$
 \{h:h^2=R\}\longrightarrow\{z:z^2=c^2R\},
 \qquad h\longmapsto ch,
 \qquad z\longmapsto c^{-1}z.
$$

Consequently $H_0$ is uniform on all four roots of $R_0$ under
that full conditioning. Further public acceptance tests preserve
this statement. Forgetting some of the old transcript also preserves
it: every remaining mixture component is uniform on the same fiber
specified by $R_0$. There is no restricted interval law for the
private root and no publication of a private sign.

For several saved roots with the original product-fiber law, public
coordinatewise scalings give the same product-fiber law, even when
the scalings depend on the whole public transcript. Reusing a saved
root does not create another independent private direction.

## 3. Parent count and reconstruction

Small primes at most $B>1$ can remain in the known rational base
correction. Let $r$ count the distinct primes above $B$ dividing
$UV$. Then

$$
 B^r\le UV\le M^2,\qquad
 r\le\frac{2\log M}{\log B}=O(n/\log B),
 \qquad n=\mathrm{bitlength}(N).
$$

The empty parent list is allowed. This bound does not require the
original coordinates to have at most $2k$ prime occurrences.
Each surviving prime has odd valuation and needs at most one
parent request from this rational record. Primes whose valuations
are even are absorbed into $a,b$, not forwarded as extra parents.
An upper cutoff or a common good-parent condition must still be
tested or proved for this changed source; the count alone supplies
neither one.

The public scaling can be undone in reconstruction. If an acquired
public root $Y_0$ has $Y_0^2=R_0\bmod N$, put
$Y=c^{-1}Y_0$. Then $Y^2=R$ and

$$
 H-Y=c^{-1}(H_0-Y_0)\pmod N.
$$

Since $c$ is a unit, these two differences have the same gcd with
$N$. Products of several records carry the product of the same
known correction factors. The change therefore preserves the
congruence-of-squares readout; it does not assert that a public
root or a relation has already been acquired.

## 4. Paid work and existing finite core

Given the two complete factor lists, computing the square parts,
squarefree parts, signs, modular inverses and corrected root takes
polynomial bit work in $n$. The whole attempt still pays for the
original two factorizations of integers at most $M$, including
their failed work, and for every later parent search. Their costs
are bounded conditionally on the public history before each call,
as in the existing recursive ledger. No current-input factorization
oracle or new complete runtime bound is supplied here.

The existing
[ClassSquareCancellation core](class-square-cancellation-formalization.md)
contains `classSquareFiberEquiv`, the actual group equivalence
from a square-root fiber to the squaring kernel. For any root $r$
of $R$, composing that equivalence at $r$ with the inverse
equivalence at $cr$ gives exactly $h\mapsto ch$ above. The choice
of $r$ is only a proof of the equivalence; the implemented map
uses the public $c$ and the already saved root. This reuses the
checked finite fiber algebra. Integer factor-list acquisition,
conditional distributions, parent counts and costs are the
ordinary arguments in this note. No new Lean module or check is
needed.

The [sharp narrow-shape count](private-shape-density-sharpness.md)
still applies to its original squarefree interval event. The
operation here permits a broader event before square-part removal.
A quantitative benefit requires a new count and a compatible
common parent law; neither is inferred from this transport identity.
