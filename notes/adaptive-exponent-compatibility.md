# Acquired exponent compatibility for the adaptive quadratic source

The [adaptive remainder source](adaptive-quadratic-remainder-source.md)
uses distinct positive integer lifts $C_i$ and the quadratic orders

$$
 k_i(Y)=Y^2+C_iY-1,
 \qquad A\bmod k_i=-Y^{2e_i},\qquad e_i\ge0.
$$

This note acquires three parts of its exponent search: exact scalar
pair tests and orders clipped at a supplied bound; an exact uniform
sampler for an explicitly constructed compatible subfamily; and a
shared integral interpolation recurrence for all common shifts of an
exponent pattern. None requires factoring the differences $C_j-C_i$.
The sampler does not reject on pair incompatibility. Full integer
interpolation, the modular constant condition, degree and signature
still require their separate exact tests. Their admission probability
is not established here.

## 1. The pair test is scalar Lucas divisibility

Fix $C>0$ and work in the actual free rank-two order

$$
 O_C=\mathbb Z[y],\qquad y^2+Cy-1=0.
$$

The identity $y(y+C)=1$ supplies the integral inverse. Conjugation sends
$y$ to $y'=-C-y$, and $yy'=-1$. Define the integer Fibonacci and Lucas
sequences at $C$ by

$$
 \begin{gathered}
 F_0=0,\quad F_1=1,\quad F_{k+2}=CF_{k+1}+F_k,\\
 L_0=2,\quad L_1=C,\quad L_{k+2}=CL_{k+1}+L_k.
 \end{gathered}
$$

The ordinary root-power recurrence gives

$$
 y^k+(y')^k=(-1)^kL_k,
 \qquad
 y^k-(y')^k=(-1)^{k-1}F_k(2y+C)
 \quad(k\ge1).
$$

Since $y^{-k}=(-1)^k(y')^k$, multiplying the actual difference
$y^{2k}-1$ by the known unit $y^{-k}$ gives

$$
 y^k-y^{-k}=
 \begin{cases}
 -L_k,&k\text{ odd},\\
 -F_k(2y+C),&k\text{ even}.
 \end{cases}
$$

Let $D\ne0$ be any integer, including an even or composite one.
Reduction modulo $D$ retains the basis $1,y$. Multiplication by $y^{-k}$
is invertible there. Consequently, for $k>0$,

$$
 y^{2k}=1\text{ in }O_C/DO_C
 \quad\Longleftrightarrow\quad
 \begin{cases}
 D\mid L_k(C),&k\text{ odd},\\
 D\mid\gcd(C,2)F_k(C),&k\text{ even}.
 \end{cases}
$$

For even $k$ the two literal coefficient tests are
$D\mid CF_k$ and $D\mid2F_k$; their conjunction is precisely the
displayed gcd test. For $k=0$ the pair condition is automatic. All
statements are unchanged on replacing $D$ by $|D|$.

For the source pair $(i,j)$, use $C=C_i$ and $D=C_j-C_i$. The equality
of ideals $(k_i,k_j)=(k_i,D)$ proves that this is exactly the two-residue
integer interpolation condition for $k=|e_i-e_j|$. It does not replace
the simultaneous interpolation conditions for three or more indices.

## 2. Exact clipped orders and a compact description of the whole box

Let $0\le e_i\le E$, where the numerical bound $E$ is charged. At each
$C_i$, compute the two displayed recurrences through index $E$ once.
For every pair, test scalar divisibility and retain its least positive
successful index $d_{ij}\le E$, if there is one.

The element $y^2$ is a unit in the finite ring $O_{C_i}/DO_{C_i}$.
If a successful index occurs, the least one is its actual order:
division with remainder shows that every other successful index is a
multiple of it. If no successful index occurs by $E$, no nonzero
difference allowed in the box can work. The exact pair constraints are
therefore

$$
 \begin{cases}
 e_i\equiv e_j\pmod{d_{ij}},&d_{ij}\text{ acquired},\\
 e_i=e_j,&\text{no positive hit through }E.
 \end{cases}
$$

For $E=0$ only the all-zero tuple exists. For $|D|=1$ and $E\ge1$ the
order is one and the pair imposes no restriction.

If the lift bit lengths are at most $L$, recurrence values have
$O(1+E(L+1))$ bits. Computing and testing all of them costs
$\mathrm{poly}(s,E,L)$ bit operations. No factorization, group-order
oracle, or search beyond the supplied bound is used.

The constraints have a polynomial-size exact integer-lattice
description: introduce one integer $z_{ij}$ per congruence and impose
$e_i-e_j-d_{ij}z_{ij}=0$, retaining the equality edges literally.
Integer-kernel computation and projection acquire a generating set for
all unbounded integer solutions; intersecting with $[0,E]^s$ describes
exactly the bounded pair-compatible tuples. This representation is not
asserted to count, enumerate or uniformly sample that general
intersection. In particular, the number of tuples need not be
polynomial. Equality edges can be collapsed by connected components,
without losing any bounded solution.

## 3. A uniform compatible source with a publicly chosen period

There is nevertheless a directly executable conditional sampler.
Choose any integer $M\ge2$ of permitted numerical size and use the
exponent box $0\le e_i<M$. For each pair test whether $y^{2M}=1$ in
the actual pair quotient.

If the test succeeds, acquire its exact order $d_{ij}\mid M$ by
factoring the small, public integer $M$ and repeatedly removing a
prime divisor from the current order candidate whenever the smaller
power is one. If the test fails, assign $d_{ij}=M$ and require exact
equality of the two exponent representatives. Factoring $M$ is paid by
a sieve or trial division in polynomial work in its numerical value;
the differences $D$ are not factored. Powers can be tested by the
scalar recurrences or by binary powering in the explicit rank-two
quotient.

Every assigned $d_{ij}$ divides $M$. Define the concrete subfamily

$$
 \mathcal E_M=\{e\in\{0,\ldots,M-1\}^s:
                      e_i\equiv e_j\pmod{d_{ij}}\text{ for all pairs}\}.
$$

Every member passes every original pair test. A failed $M$th-power
test was replaced by equality, which always passes. This may exclude
valid pairs whose true order is smaller than $M$ but does not divide
$M$. Thus it is a restricted family, not an unconditional claim to
sample every pair-compatible tuple in the box. It is nonempty, since
all constant tuples belong to it.

When every clipped order from Section 2 divides $M=E+1$, this same
construction does sample the entire compatible box. A pair with no
positive hit below $M$ permits only equality, whether its true order
is exactly $M$ or larger.

### The actual digit-component bijection

For each prime power $p^a\Vert M$ and each $1\le k\le a$, construct
the graph on the $s$ indices whose edges satisfy $p^k\mid d_{ij}$.
Write $c_{p,k}$ for its number of connected components. These graphs
lose edges as $k$ increases, so their component partitions refine.

Choose one independent uniform digit in $\{0,\ldots,p-1\}$ for each
component at each level $k$. Give index $i$ the digit of its component
as its $(k-1)$st base-$p$ digit. Assemble its residue modulo $p^a$,
then use CRT across the prime powers to obtain the unique integer
$e_i\in[0,M)$.

This is a bijection from the displayed digit choices onto
$\mathcal E_M$. For the forward direction, an edge with
$p^b\mid d_{ij}$ puts its endpoints in the same component at every
level through $b$, so their first $b$ digits agree. Conversely, a
compatible tuple has equal residues modulo $p^k$ along every edge
of the level-$k$ graph. Equality propagates along paths, so its
$(k-1)$st digit is constant on each component. Its digits recover the
unique original choices. CRT preserves uniqueness.

In particular, the exact cardinality is acquired as

$$
                   |\mathcal E_M|=\prod_{p^a\Vert M}
                                 p^{\sum_{k=1}^a c_{p,k}},
$$

and independent uniform component digits give the exact uniform law
on this family, with no pair rejection. Its logarithm is at most
$s\log M$, even when the family itself is exponentially large.
Graphs, components, digit draws and CRT all have polynomial expected work in
$s,M,L$. A uniform digit uses ordinary random-bit rejection with
constant expected repetitions. Expanding the selected remainders and
running the full integer completion costs
$\mathrm{poly}(s,g,M,L,n)$, as in the adaptive-source note.

Every choice is public or uses independent public coins. Consequently
this exponent conditioning preserves the saved square roots' complete
conditional fibers. It does not acquire a favorable probability for
the subsequent monicity, modular-value, signature or component-rank
tests.

The [checked digit companion](exponent-component-digits-formalization.md)
defines the actual expansion and restriction for idempotent component
representatives and proves that they are inverse, deriving the product
cardinality. Acquiring the graphs, the Lucas tests, base-$p$ assembly,
CRT, the uniform law and all costs remain ordinary proofs.

### Noncommon tuples are acquired at constant additional cost

Assume $s\ge1$ and put $Z=|\mathcal E_M|$. The compatible subgroup
contains the diagonal subgroup of all constant tuples, of size $M$.
Thus $Z=Mr$ for an integer $r\ge1$. This also follows directly from
the count: every level graph has at least one component, so the
displayed product contains $\prod_{p^a\Vert M}p^a=M$ as a factor.

If $Z=M$, the exact count certifies that every compatible tuple is
common. If $Z>M$, then $r\ge2$, and

$$
       \Pr[e\text{ is noncommon}]=1-\frac MZ\ge\frac12.
$$

Rejecting the common tuples therefore acquires the exact uniform law
on all noncommon tuples of $\mathcal E_M$ in at most two expected
draws. Both the existence decision and this rejection are public.
This removes common-exponent draws at constant additional cost
whenever the acquired family contains any alternative. It still does
not ensure that the remaining tuple passes the global completion
tests.

### Top-level power graphs decide and construct a noncommon tuple

The existence decision has a more direct form. For every prime $p\mid M$,
write $p^a\Vert M$ and construct the graph with edge $(i,j)$ exactly
when the actual pair quotient fails

$$
                              y^{2M/p}=1.
$$

This is precisely the earlier top-level graph with condition
$p^a\mid d_{ij}$. If the $M$th-power test succeeded, its acquired order
divides $M$, and it fails to divide $M/p$ exactly when its $p$-valuation
is $a$. If the $M$th-power test failed, the smaller power cannot be
one either, and the assigned modulus is $M$. Thus the graph can be
acquired directly by power tests, without computing all pair orders.

There is a noncommon tuple in $\mathcal E_M$ if and only if at least
one of these top-level graphs is disconnected. Indeed, component
partitions refine as $k$ increases; the product count exceeds $M$
exactly when some level has more than one component, which is
equivalent to that happening at a top level.

If a top graph for $p$ is disconnected, select one nonempty proper
component $S$ and set

$$
                  e_i=\begin{cases}M/p,&i\in S,\\0,&i\notin S.\end{cases}
$$

Pairs on the same side have difference zero. Every crossing pair
passes the smaller-power test by construction. Its $M$th-power test
therefore also passes and its actual order divides $M/p$. The tuple
belongs to $\mathcal E_M$ and is noncommon, with all coordinates
strictly below $M$. This is an explicit polynomial-cost witness,
not just a count proving existence. The uniform noncommon sampler
still uses the full digit construction when that law is desired.
Neither assertion decides feasibility of all bounded exponent tuples
outside the chosen period family.

## 4. All common shifts share one integral completion

Put $H(Y)=\prod_i k_i(Y)$, so $H(0)=(-1)^s$. For every exponent tuple
$e$, let $A_e\in\mathbb Q[Y]$ denote the unique polynomial of degree
less than $2s$ with $A_e\equiv-Y^{2e_i}\pmod{k_i}$. Existence over
$\mathbb Q$ follows from the pairwise coprimality of the distinct
irreducible quadratics.

The class of $Y$ is an explicit integral unit modulo $H$. Writing
$H(Y)=YJ(Y)+h_0$, $h_0=(-1)^s$, gives

$$
                    Y\bigl(-h_0J(Y)\bigr)=1\pmod H.
$$

For a nonnegative common shift $t$, uniqueness of the rational
interpolant proves the literal identity

$$
                 A_{e+t\mathbf1}
                       =\mathrm{rem}_H\bigl(Y^{2t}A_e\bigr).
$$

The same identity with the displayed inverse handles negative shifts
whenever the final exponents remain nonnegative. Reduction by the
monic integer $H$, and multiplication by $Y$ or its inverse, preserve
integer coefficients. Hence a pattern has an integral interpolant if
and only if every one of its common shifts has an integral interpolant.

Normalize a bounded pattern by subtracting its smallest exponent.
For that relative pattern, acquire the unique rational interpolant and
test integrality. Equivalently, solve the integer remainder equations
with all $2s$ coefficient variables and no monicity, lower-degree or
modular-value constraint. If it is nonintegral, every common shift is
rejected at once. Otherwise all permitted common shifts are acquired
by the single recurrence

$$
                        A\longmapsto\mathrm{rem}_H(Y^2A).
$$

Run the exact degree, leading-coefficient, modular-value and field
tests on each orbit member. This pays for every shift; it does not
assume those properties are invariant. There are at most $E+1$ shifts
inside $[0,E]^s$. The coefficients of $H$ have
$O(s(L+1))$ bits, and each step increases coefficient bit lengths by
at most a polynomial in $s,L$. The initial rational interpolation
also has polynomial input and output bit size, with all $E$-dependent
remainders expanded. Thus the entire orbit is acquired in
$\mathrm{poly}(s,E,L,n)$ work.

These operations replace repeated independent pair testing and repeated
interpolation by an explicit compatible source and shared orbits. They
do not turn exponentially many relative patterns into a polynomial
list. Nor does a monicity-only rejection exclude broader constructions
in which the anchor is allowed to be nonmonic while the completed
polynomial remains monic. The unresolved step is a useful conditional
admission bound after the fully acquired compatibility sampler and
completion tests, or another paid way to select the relative pattern.
