# Adaptive collar refinement with affine leaves

The [candidate readout](collar-candidate-readout.md) uses a chosen uniform
collar width. Here exact counts discard empty cells, and an entire
collinear candidate set is resolved by one quadratic equation. Only a
noncollinear set is subdivided. Endpoint tangents make the masks nested;
their area gives deterministic $O(N^{1/3}\mathrm{poly}(n))$ bit work and
polynomial working storage, without prescribing a uniform width to the
algorithm. This removes the divisor-function factor from this collar
route. It does not improve the stronger existing selector baseline or
establish polynomial expected work.

The [checked geometry core](endpoint-tangent-collars-formalization.md)
proves the actual boundary identities, child inclusions, product retention
and defect bound below. The [checked line and area core](collar-line-readout-formalization.md)
also derives the actual quadratic, discriminant and vertex-area identities.
Identifying the whole collar with its vertex triangle, lattice collinearity,
the complete line resolver, count acquisition and all algorithmic costs
remain ordinary proofs.

## 1. Nested endpoint collars

Apply the elementary even-semiprime and exact-square preprocessing.
Otherwise $N=pq$ with distinct odd primes $p<q$, and
$T=2^n>N$, where $n=\mathrm{bitlength}(N)$. Supply an integer interval
$I\subseteq[2,\lfloor\sqrt N\rfloor]$. There are $R=O(n)$ dyadic source
bands $[A,2A)$ meeting $I$. Empty $I$ is immediate.

For rational $0<a<b$ in one band, put

$$
 L_v(x)=\frac{N(2v-x)}{v^2},\qquad
 U_{a,b}(x)=\frac{N(a+b-x)}{ab}.
$$

Its node consists of the physical integer pairs satisfying

$$
 P\in I\cap[\lceil a\rceil,\lceil b\rceil-1],\quad P\text{ odd},
 \quad 1\le Q<T,\quad
 \max\{L_a(P),L_b(P)\}\le Q\le U_{a,b}(P).
$$

This uses endpoint tangents, not the midpoint-only lower mask of the
earlier construction. For a split $a<c<b$, the upper bounds obey

$$
 U_{a,b}(x)-U_{a,c}(x)
   =\frac{N(b-c)(x-a)}{abc}\ge0\quad(a\le x\le c),
$$

and the right-child difference is
$N(c-a)(b-x)/(abc)\ge0$. On the left interval $L_c\ge L_b$;
on the right interval $L_c\ge L_a$. These inequalities follow directly
by putting the tangent differences over their positive denominators.
Thus both child masks are subsets of the parent. Their integer source
ranges are disjoint, including a split at an integer value of $c$.

Every target point on $Q=N/P$ remains in its unique child. Moreover
every retained point satisfies

$$
 |PQ-N|\le\frac{N(b-a)^2}{4ab}.
$$

The upper defect is $N(P-a)(b-P)/(ab)$. The lower defect is at most
$N\min\{(P-a)^2/a^2,(b-P)^2/b^2\}$, whose maximum is
$N(b-a)^2/(a+b)^2$ at $P=2ab/(a+b)$. Since $(a+b)^2\ge4ab$,
the displayed common bound follows.

At depth $j$ of midpoint splitting within $[A,2A)$, the interval length
is $A/2^j$, so the common public defect bound is

$$
                         H_j=\frac{N}{4\cdot4^j}.
$$

Each node has constantly many rational linear inequalities after
$P=2u+1$. The exact affine-floor-sum algorithm in the candidate note
counts it, and every coordinate restriction, in polynomial bit work.
For depths $O(n)$ all coefficients have polynomially bounded bit length.
No Fourier grid, approximate count or unacquired lattice oracle is used.

## 2. Resolving a whole affine candidate set

Suppose the exact node count is $M\ge2$. Unrank the first two distinct
points $(P_1,Q_1),(P_2,Q_2)$ by count-guided coordinate bisection. Put

$$
 A_0=Q_2-Q_1,\quad B_0=P_1-P_2,\quad
 C_0=A_0P_1+B_0Q_1.
$$

At least one of $A_0,B_0$ is nonzero. Intersect the node with
$A_0P+B_0Q=C_0$, expressed by two linear inequalities, and count it.
Equality of this count with $M$ proves that **all** candidates lie on
this line. The two unrankings and the extra count cost polynomial bit
work, independently of $M$.

If $B_0=0$, the line fixes $P$; test whether its positive integer value
divides $N$ and whether the resulting point belongs to the original
node. If $A_0=0$, do the same with the fixed coordinate $Q$. Otherwise
every product point on the line satisfies

$$
                  A_0P^2-C_0P+B_0N=0.
$$

Compute the signed integer discriminant
$\Delta=C_0^2-4A_0B_0N$. If it is negative or not a perfect square,
there is no integer target. Otherwise test the at most two values
$(C_0\pm\sqrt\Delta)/(2A_0)$ for exact integrality, recover $Q$, and
verify every original node restriction and $PQ=N$. This also handles a
double root. All integers involved have $O(n)$ bits. Thus an arbitrarily
large collinear candidate set is completely resolved in polynomial
work, whether or not it contains a factor.

## 3. The complete public algorithm and its area bound

Process the dyadic-band roots in depth-first order. At each reached node:

1. Acquire its exact integer count. If zero, discard the node.
2. If the count is one, use count-guided coordinate bisection to unrank
   the unique point, test $PQ=N$, and otherwise discard the node.
3. If the count is at least two, apply the line test and resolver above.
   If the candidates are not collinear, split at $(a+b)/2$ and process
   both children, retaining their prefix and box restrictions.

A tested target gives a verified factor and prefix answer one. Exhaustion
gives prefix answer zero. A resolved affine leaf is discarded as a
whole; its nontarget points are never enumerated or retried.

The closed endpoint collar is the triangle with vertices

$$
 (a,N/a),\quad (b,N/b),\quad
 \left(\frac{2ab}{a+b},\frac{2N}{a+b}\right).
$$

Its determinant gives the exact area

$$
 \mathcal A_{a,b}=\frac{N(b-a)^3}{2ab(a+b)}
       \le\frac{N}{4\cdot8^j}
$$

for a depth-$j$ cell in $[A,2A)$. Three noncollinear integer points
have triangle area at least $1/2$, because their doubled area is a
nonzero integer determinant. Hence every candidate set in a collar of
area less than $1/2$ is collinear. The odd-source and prefix restrictions
only reduce that set.

Let $J$ be the least nonnegative integer with $8^J\ge N$. Then the
area is at most $1/4$ at depth $J$, so every such node is resolved
without splitting. There are at most $R(2^{J+1}-1)=O(RN^{1/3})$ nodes
in the complete forest. Every node has polynomial bit cost, giving

$$
                 O(N^{1/3}\mathrm{poly}(n))
$$

deterministic work. Neither candidate enumeration nor a bound on
neighboring divisor counts is required for this guarantee. The program
may stop much earlier; it needs only the local count and line test,
not $J$ as a subdivision instruction.

Generate roots sequentially; retain only the depth-first stack and
current arithmetic data. Working storage is polynomial in $n$.

## 4. What actually controls the visited work

Let $A_j$ be the number of reached depth-$j$ nodes whose actual candidate
sets are noncollinear and which are therefore split. If $V$ is the
number of nodes processed, then

$$
                         V\le R+2\sum_{j<J}A_j.
$$

The complete count, collinearity test and readout add only a polynomial
factor per visited node.
This is an actual instance-sensitive work bound. The costly continuation
count is $A_j$, not the total number of candidate points. A node with
many collinear points contributes no descendants.

For a uniform analysis, let $M_j$ count all candidates in the complete
depth-$j$ partition, including cells the adaptive algorithm never visits.
The masks at that level have disjoint source ranges. Therefore

$$
 A_j\le\min\{R2^j,M_j/3\},\qquad
 M_j\le(2\lfloor H_j\rfloor+1)D_N,
 \quad D_N=\max_{1\le m\le2N}\tau(m).
$$

The second inequality is the actual positive-pair/divisor encoding from
the candidate note. It is an optional mass envelope, not a prerequisite
for the sharper area-based time bound. No neighboring integer is factored
or counted by the algorithm. For particular inputs the acquired $A_j$
can be much smaller than either upper envelope; a polynomial bound for
their total on every semiprime has not been proved.

## 5. A random traversal law, without a drift assumption

One simple randomized policy keeps this same finite tree, chooses a
uniform order for its $R$ roots, and flips a fresh fair coin for the
order of the two children at each split. Consider the full interval,
and define the complete tree by continuing exploration even after the
unique target leaf would be resolved. Its shape and counts are independent
of these ordering coins. Let $V_*$ be its total node count and $d_*$
the number of nodes on the target's root-to-leaf path.

Every path node is reached before success. Every other node belongs to
an off-path root or to the opposite subtree at its first divergence
from that path. That entire subtree is explored before the target
with probability exactly one half. Linearity, without independence
between these visitation events, gives

$$
               \mathbb E V_{\mathrm{visited}}=(V_*+d_*)/2.
$$

The analogous identity holds for a fixed additive per-node work ledger.
Root permutation costs polynomial work in $n$; the one random bit at
each visited split is included in that node's ledger.
Thus randomizing traversal order alone supplies no general asymptotic
improvement over the completed tree. This assertion concerns this
particular policy, not randomized changes to the geometry.

Changing the collar geometry can change the tree itself. The separate
[random-offset construction](random-offset-collar-refinement.md) derives
an actual conditional one-point survival law with finitely many random
bits. That mass law alone does not bound the noncollinear continuations
charged here. The useful next proof would control the expected total
number of these continuations for a constructed policy, together with
its counting, line tests, refinement and unsuccessful readouts. No
arbitrary drift or useful-seed probability is assumed above.

The subsequent [coarse-cap argument](coarse-collar-noncollinearity.md)
proves that every completed balanced-band tree has
$\Omega(N^{1/4})$ leaves, regardless of offsets. Under the specified
uniform root order and target-only stopping rule it also gives that
expected lower bound for each fixed input. Thus those particular
policies require an additional operation to achieve polynomial
expected work; adaptation and traversal randomization alone do not
establish it. The [Gram construction](collar-gram-refinement.md)
acquires a joint noncollinearity statistic for studying such operations,
without yet supplying a faster collective readout.
