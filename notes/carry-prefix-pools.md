# Exact prefix pools over an unknown multiplicand

The carry transition is not restricted to pointwise evaluation at a
supplied multiplicand. A concrete masked family admits an exact sum over
an exponentially long progression of possible multiplicands. Its
incoming carry is free; the initial-zero and final-product conditions
remain separate constraints.

## 1. An exact selector interval

Put M=2^r and fix 0≤v<M. For positive odd a, the guarded block relation is

$$
                         MD+v=C+ab,
      \qquad 0\le C,D<a,\quad 0\le b<M.
$$

Each D determines C=(MD+v) mod a and b=floor((MD+v)/a), and each C has
one D because M is invertible modulo a. The internal row states and
selector bits are unique. Thus a count of allowed D is the exact natural
trajectory count, not a count of spurious states or a parity surrogate.

For 0≤L≤U≤M, define

$$
 e_a(j)=\left\lceil\frac{aj-v}{M}\right\rceil
       =\left\lfloor\frac{aj+(M-1-v)}{M}\right\rfloor.
$$

The selector mask L≤b<U is exactly e_a(L)≤D<e_a(U). No clipping is
needed: e_a(0)=0, e_a(M)=a and e_a is monotone. Hence

$$
                         W(a)=e_a(U)-e_a(L).
$$

This interval and its cardinality are checked in
[SelectorPrefixIntervals](../formalization/Wimmelbilder/SelectorPrefixIntervals.lean).
Oddness is needed for the carry-permutation interpretation, while the
quotient interval identity itself holds for every positive a.

## 2. Sum the unknown multiplicand without enumerating it

Let a_i=A+di for 0≤i<n, with positive odd A, positive even d and n≥0.
This includes intervals of odd numbers and fixed low-bit prefixes of
the multiplicand. Define

$$
 F(n,m,s,t)=\sum_{0\le i<n}\left\lfloor\frac{si+t}{m}\right\rfloor.
$$

The complete pool count is

$$
 P(n)=F(n,M,dU,AU+M-1-v)-F(n,M,dL,AL+M-1-v).
$$

Euclidean floor summation evaluates each term without listing the n
multiplicands. First remove the integral parts of s/m and t/m. For
0≤s,t<m, put q=floor((sn+t)/m) and z=(sn+t) mod m. If q=0 the sum is
zero; otherwise lattice-point reciprocity gives

$$
                         F(n,m,s,t)=F(q,s,m,z).
$$

The positive modulus strictly decreases after a nonterminal reduced
step. The signed implementation permits arbitrary integral s,t by
Euclidean divmod before that step. With B bounding the numerical width
r and the bit lengths of the other inputs, all intermediates have O(B)
bits, there are O(B) Euclidean steps, and O(B³) classical bit work is a
conservative bound. The count may itself be exponentially large; its
binary length is O(B). The [interval-count note](carry-interval-counts.md)
gives the independent recurrence and implementation scope.

## 3. Exact unranking and the width convention

Order the pool by a, then D. A full-range binary search finds the unique
index j with P(j)≤R<P(j+1), for rank 0≤R<P(n). Its state is

$$
 D=e_{a_j}(L)+R-P(j),\quad
 b=\left\lfloor\frac{MD+v}{a_j}\right\rfloor,\quad
 C=(MD+v)\bmod a_j.
$$

This is an exact bijection between ranks and legal trajectories.
O(log(n+1)) floor-sum calls give a conservative O(B⁴) bit bound.
A uniform integer rank therefore gives a uniform trajectory with no
rejection on a or C. Ideal bit rejection generates such a rank in fewer
than two proposals in expectation. There is no corresponding assertion
that conditioning the returned C to be zero is inexpensive.

The frozen [baseline source](../code/carry_prefix_pool.py) says
“polynomial in binary input lengths” in its unranking docstring. The
precise convention here includes r as a represented word width, or the
r+1-bit modulus M, not merely the bit length of the integer r. The code
records r+1 storage-bit charges when it materializes 2^r. In the public
arithmetic application r is bounded by the input word length. This
clarification leaves the declared source/result binding unchanged.

## 4. A proved short interval for the rank index

Full-range binary search is unnecessary for broad selector windows.
Let w=U−L>0, n≥1, and define

$$
 S(j)=Aj+\frac{dj(j-1)}2,\qquad Q(j)=\frac{wS(j)}M.
$$

Each difference of floors differs from a_iw/M by less than one. Thus
P(0)=Q(0)=0 and |P(j)−Q(j)|<j for j≥1. Let j_0 be the largest j≤n
with Q(j)≤R, and put

$$
                  H=\left\lceil\frac{nM}{wA}\right\rceil.
$$

The actual index j lies in

$$
            [\max(0,j_0-H),\;\min(n-1,j_0+H)].
$$

To prove this, every increment of Q is at least wA/M, and H increments
sum to at least n. If j<j_0−H, then
Q(j+1)≤Q(j_0)−n≤R−n, so P(j+1)≤R, a contradiction. If j>j_0+H,
then j_0<n and Q(j_0+1)>R, so Q(j)>R+n and P(j)>R, again a
contradiction. When j_0=n only the lower exclusion is needed. Zero-weight
rows and plateaus of P do not invalidate the argument.

The smooth index itself is acquired by integer arithmetic. Put
T=floor(RM/w), B_0=2A−d. For d>0,

$$
 j_0=\min\!\left(n,
 \left\lfloor\frac{\lfloor\sqrt{B_0^2+8dT}\rfloor-B_0}{2d}\right\rfloor
 \right).
$$

The integer-root formula solves S(j)≤T; S is increasing on natural j.
It also covers B_0<0. The final binary search uses only the proved
clipped interval. Its count-query bound is

$$
 O\!\left(1+\log\min\{n,2H+1\}\right).
$$

If w/M is bounded below by a positive constant and n=O(A), H=O(1).
The unranking cost then becomes O(B³) conservatively, including the
integer root and exact floor sums. This is an acquired bound, not a
window fitted to observed outcomes. The implementation uses a separate
[quantile module](../code/carry_prefix_quantile.py), preserving the frozen
baseline. The full-range method remains available for general windows;
localization never needs to search more than the whole progression.

## 5. Remaining arithmetic constraint

The pool sums over an unknown a, but also over C. Imposing C=0 restores
the congruence ab≡v modulo M inside the specified multiplicand and
selector intervals. It cannot be removed by the carry permutation law.
For a fixed selector prefix, a different tractable class follows from
an arithmetic progression and affine carry states; see
[carry-mask composition](carry-mask-composition.md).

The full factor endpoint and any outside incidences must remain in an
actual contraction. The new pool provides an exact acquisition/counting
primitive and sampler for its stated family. Its cardinality, inexpensive
count or uniform sampler is not a proved factor success probability.
The remaining inverse-interval operation is isolated in
[the reduction note](inverse-interval-parity-path.md).

Finite literal checks, large declared outcomes and independent replay
are kept in [the experiment note](large-carry-prefix-pool-runs.md), outside
the manuscript. The Euclidean and quantile algorithms and their full bit
bounds are ordinary proofs; the Lean interval count checks their local
arithmetic input, not their entire implementation.
