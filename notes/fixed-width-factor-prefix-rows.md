# Query every upper child at one fixed modulus

The useful new statement is about the **whole prefix-query schedule**:
every queried upper child has endpoint ratio less than two, so its one-step
cofactor window can be counted at the fixed modulus $2^n$, where $n$ is
the bit length of $N$. The quotient tightening itself is already proved in
[shared residual normalization](shared-residual-normalization.md) and
[product-tightening cost](product-tightening-cost.md). No repeated endpoint
tightening loop is used here.

This is a new analytical representation and readout plan. It changes none
of the existing fixed-input experiments, their wider modulus, or their
recorded unresolved outputs. There are no new numerical calls.

The actual upper-child inequality, product bound, modular lift uniqueness
and floor/ceiling cofactor equivalence are Lean-checked in
`FixedWidthPrefix`; see [the precise scope](fixed-width-prefix-formalization.md).
The full adaptive schedule and its acquisition costs remain ordinary.

## 1. One exact rectangle for a ratio-two interval

Let $N>1$ be odd, $n=\mathrm{bitlength}(N)$, $M=2^n>N$, and
$S=\lfloor\sqrt N\rfloor$. For integers

$$
                   2\le\ell\le r\le S,\qquad r<2\ell,
$$

put

$$
 L=\left\lceil\frac Nr\right\rceil,
 \qquad H=\left\lfloor\frac N\ell\right\rfloor,
 \qquad I=[\ell,r],\quad J=[L,H].
$$

Masks mean the odd residues in these integer intervals. An empty $J$
gives a zero rectangle. Otherwise every product in $I\times J$ satisfies

$$
                    0<ab\le rH<2N<N+M.
$$

The preceding lift $N-M$ is negative. Thus, although a product may exceed
$M$, the only integer in this product range congruent to $N$ modulo $M$
is $N$ itself. Consequently the exact integer identity is

$$
 \boxed{K_M(N;I,J)
   =\#\{d\in[\ell,r]:d\mid N\}.}
$$

Every divisor in $I$ has its unique cofactor in $J$; conversely every
counted pair has product exactly $N$. The equality holds before reducing
counts modulo two and does not assume that $N$ is semiprime. It requires
only one pair of public integer divisions.

In the half-open descriptor convention, the physical intervals are
$[\ell,r+1)$ and $[L,H+1)$. Their odd-index intervals are
$[\lfloor\ell/2\rfloor,\lfloor(r+1)/2\rfloor)$ and
$[\lfloor L/2\rfloor,\lfloor(H+1)/2\rfloor)$. Each is one literal
full-modulus mask, with no periodic lifting or band expansion.

## 2. Query only the upper half

Now assume the distinct odd-semiprime promise $N=pq$, $p<q$. Exactly
one divisor lies in $[2,S]$, namely $p$. Maintain a public interval
$[\ell,r]\subseteq[2,S]$ certified to contain that one divisor.
If $\ell<r$, set

$$
       m=\left\lfloor\frac{\ell+r}{2}\right\rfloor,
       I_+=[m+1,r],
       J_+=\left[\left\lceil\frac Nr\right\rceil,
                   \left\lfloor\frac N{m+1}\right\rfloor\right].
$$

Because $2(m+1)>r$, the queried interval $I_+$ always meets the ratio-two
condition, even when the parent interval is broad. Read only

$$
                           b=K_M(N;I_+,J_+)\pmod2.
$$

Its exact count is zero or one. If $b=1$, retain $I_+$; if $b=0$, retain
$[\ell,m]$. The parent count-one certificate gives the other child's
value, so no lower-child query is needed. A lower child can remain broad;
that causes no problem because its next **queried** upper child again has
ratio less than two.

After at most $\lceil\log_2(S-1)\rceil$ such queries the interval is a
singleton, which is checked by ordinary division of $N$. This statement
is an exact reduction to the supplied parity readouts, not an algorithm
for acquiring those readouts. When they come from a random fingerprint,
their error allocation and the final divisor verification remain part of
the complete trial.

No factor-size balance is assumed. The supplied input and all interval,
cofactor and modulus calculations are public. Every actual query uses
the same $n$-bit modular precision; the earlier
$n+\lceil n/2\rceil$-bit wide-box guard is unnecessary for this schedule.

## 3. Represent the initial promise without a wrapping wide box

At modulus $M=2^n$, the raw broad rectangle
$[2,S]\times[2,N-1]$ can contain additional modular products. Its
kernel value must **not** be declared one. Instead partition $[2,S]$
into the nonempty dyadic annuli

$$
 I_j=[\ell_j,r_j],\qquad
 \ell_j=2^j,\quad r_j=\min(2^{j+1}-1,S),\quad j\ge1,
$$

and acquire each cofactor window

$$
 J_j=\left[\left\lceil\frac N{r_j}\right\rceil,
            \left\lfloor\frac N{\ell_j}\right\rfloor\right].
$$

There are at most $\lfloor\log_2 S\rfloor$ terms. Every annulus meets
$r_j<2\ell_j$. The known initial row is therefore

$$
 Q_0=\sum_j\mathbf1_{I_j}\otimes\mathbf1_{J_j},
 \qquad K_M(N;Q_0)=1\quad\text{in }\mathbb F_2.
$$

Its terms have disjoint first-coordinate supports. The right-hand side
uses exactly the semiprime promise, not a known factor or an evaluated
inverse count. All terms share the numerator and the fixed modulus.
This replaces the whole integer divisor count by a sum of safe rectangles;
it is not a modulus reduction of the unchanged wide rectangle.

Any current interval or requested smaller prefix can similarly be
intersected with these annuli. Each nonempty intersection still has
endpoint ratio less than two and has one exact cofactor window. Thus a
parent's count-one row has at most $O(n)$ separable terms at the same
modulus, while each queried upper child needs just one rectangle.

## 4. Product-zero and transport certificates retain every term

The branch bookkeeping can be expressed through exact finite rows.
Suppose a safe parent rectangle $I\times J$ is split on its first
coordinate. A child's tightened window $J'$ lies inside $J$. The removed
lower strip has products strictly below $N$; the removed upper strip has
products strictly above $N$. Both remain inside the parent's product
range $(0,2N)$, so neither can contain another lift of $N$ modulo $M$.
Each removed strip is an independently checkable product-zero row.

Partitioning the source interval is an exact tensor identity. After adding
the zero strips, it proves the kernel relation

$$
                     K_M(N;Q_{\rm parent})
                       =K_M(N;Q_-)+K_M(N;Q_+).
$$

Apply this to every annular parent term. If an upper child crosses an
annular boundary, partition its single safe rectangle and apply the same
zero-strip rule in reverse. This certifies agreement between the single
upper-child query and the annular bookkeeping. No raw broad wrapping
rectangle is introduced along the way.

Thus the known combination is $K_M(Q_-)+K_M(Q_+)=1$ when the parent count
is one. A certified value $b$ for the upper child gives lower value $1+b$.
The scalar one is the row's right-hand side, not a constant-function
kernel term. A truthful query result is required before installing the
next count-one premise; an unverified sampled parity is not promoted to
an unconditional arithmetic fact.

The proved [known-row transport](known-row-transport-formalization.md)
then applies to the **whole** initial or current row and every certified
zero strip. For a unit $a$,

$$
 \rho_a=T_a\otimes T_{a^{-1}},\qquad
 K_M(N;\rho_aQ_0)=1,\qquad K_M(N;\rho_aZ)=0
$$

for each acquired zero row $Z$. All annular terms, output coefficients
and supplied values survive transport. The images need not have small
ordinary product ranges; their zero/one values follow from the proved
transport and the original certificates. Do not reapply a literal
interval bound to a scrambled image without acquiring valid extrema.

Initial windows use $O(n)$ divisions. The complete bisection has $O(n)$
queries and at most polynomially many interval/zero-strip certificates;
the direct conservative bookkeeping bound is $O(n^2)$ records. Computing
the square root, endpoints, quotient windows and final divisor check is
polynomial work in $n$. Inverse-kernel readout, all feature coordinates,
roots, provenance and repeated unsuccessful attempts remain separate
charges. No certificate enumerates all candidate divisors.

## 5. The precise next span problem

For a current upper-child tensor $Q_+$, form one common feature list
containing the annular promise, the current query, the acquired zero
strips and any earlier certified rows. At radius $L$, acquire the pooled
root rows and marginal rows, together with the explicitly named known
rows

$$
 \{\rho_aQ_0:a\in S_L\},\qquad
 \{\rho_aZ:a\in S_L\},
$$

and the correctly valued transports of any later certified premises.
The concrete target is membership of the **single** $Q_+$ tensor in this
valued span, or a target-specific quotient decrease toward it. All masks
remain compact modular-affine predicates after transport, so the shared
catalogue construction applies with every annular term charged.

This reduction supplies a fixed smaller modular precision, one exact
cofactor window per queried branch, and a polynomially described known
row available for transport. It has not yet proved a new individual
prefix value or shown that the added transported rows yield a span gain
over a specified root/marginal menu. The remaining question is concrete:
do these explicit annular/promise/zero rows resolve $Q_+$ at a small useful
radius or with a proved paid-progress law? No current experiment is
relabeled as answering that question.
