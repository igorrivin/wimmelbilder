# A retirement-size moment for sparse acquisition

The [sparse copy compiler](sparse-copy-intersection-implementation.md)
admits a sharper cost bound than its worst-case $r\log r$ estimate.
The bound uses the groups actually retired by a seal or a force into OUT.
It is an ordinary amortized proof. It makes no numerical assertion, does
not change the frozen compiler, and supplies no useful-prefix probability.

## 1. Exact member charges

Consider one complete invocation with $r$ atoms on each side. Let
$S$ be its number of selected-atom visits. Every comparison either
merges a selected active group of size $a$ into another active group of
size $b\ge a$, or retires the selected group by sealing or forcing it.
Record the sizes of the retired groups as $k_1,\ldots,k_t$.

These groups partition the $2r$ original vertices. A vertex belongs to
one active group until it is retired, and is never selected again after
retirement. Consequently

$$
                 \sum_j k_j=2r,\qquad
                 S=2r+\sum_{\text{merges}}a.
$$

Each force is a separate retirement. The OUT sink is not one connected
component and must not replace these individual groups in this identity.
No assertion about the connectedness of its union is needed.

## 2. The merge potential

Put $F(k)=k\log_2 k$ for $k\ge1$. For $1\le a\le b$,

$$
 \begin{aligned}
 F(a+b)-F(a)-F(b)
   &=a\log_2(1+b/a)+b\log_2(1+a/b)\\
   &\ge a+a=2a.
 \end{aligned}
$$

The first logarithm is at least one. For the second, concavity of
$\log_2$ on $[1,2]$ gives $\log_2(1+x)\ge x$ for $0\le x\le1$;
apply this with $x=a/b$. Equality holds when $a=b$.

Use potential equal to the sum of $F$ over active groups, plus a ledger
of $F(k_j)$ for all retired groups. Initially it is zero, since every
group is a singleton. Retirement transfers a term to the ledger without
changing the total. Each merge increases the total by at least twice its
selected-member charge. At completion no active groups remain. Hence

$$
 \boxed{\quad
 S\le 2r+\frac12\sum_j k_j\log_2 k_j.
 \quad}
$$

The empty family has $S=0$ and an empty retirement ledger. For nonempty
families, the universal consequence is
$S\le2r+r\log_2(2r)$. More usefully, if every retired group has size
at most $B\ge1$, then $S\le r(2+\log_2 B)$.

For a uniformly chosen original vertex, let $K_*$ be the size of its
retirement group. This is an analytical random variable, not an extra
sampling step in the compiler. Then

$$
 \mathbb E_{\rm vertex}[\log_2 K_*]
      =\frac1{2r}\sum_j k_j\log_2 k_j,
 \qquad
 S\le r\bigl(2+\mathbb E_{\rm vertex}[\log_2 K_*]\bigr).
$$

This size-weighted mean is essential: choosing a retirement group
uniformly would give the wrong distribution.

## 3. Fixed-input expected acquisition

For normalized $O(n)$-bit scales, each size-$k$ comparison costs
$O(k(n+1)^2)$ under the same schoolbook and logical-storage convention
as the implementation contract. Initialization, inverses, membership
queries, heap work and final certificates fit
$O((n+1)^2(1+S))$. Thus one completed template costs at most

$$
 O\!\left((n+1)^2
    \left(1+2r+\frac12\sum_j k_j\log_2 k_j\right)\right).
$$

For a fixed $N$, let $\mathcal D_N$ be the distinct completed template
keys, including partition versions and relative scales. Assume all
visited modulus widths are at most $n$. Define

$$
 J_N=\sum_{v\in\mathcal D_N}
       \left(1+2r_v+\frac12\sum_j k_{v,j}\log_2 k_{v,j}\right).
$$

Let $A_N$ include all other work: failed or abandoned acquisition,
reacquisition after discarded cache entries, raw wider inputs, request
and key handling, certificate transport, row formation, elimination,
point and Gram readout, and verification. The complete work then obeys

$$
             \mathbb E[C_N]
              \le\mathbb E[A_N]+O\bigl((n+1)^2\mathbb E[J_N]\bigr).
$$

No independence between discovery, atom count, retirement pattern or
useful gain is required. If atom counts themselves are random, retain
their products with the size-weighted logarithmic means inside the
expectation. A product of separate means is not justified.

The compiler is deterministic on supplied inputs. This expectation
belongs to a specified outer random acquisition policy, not to an
imagined random law for its components. The success-weighted cap theorem
can instead use a bound on this acquisition ledger along successful
whole paths, provided the full guarded execution preserves those paths
and charges every unsuccessful attempt. Prefix completion and the rest
of the tensor representation still require their own arithmetic bounds.
