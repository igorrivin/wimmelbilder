# Exact counting and sampling of a bounded carry run

The carry runs needed by the two-group arithmetic network admit exact
counting and uniform sampling in polynomial bit work. The coefficient
alphabet is the inclusive interval $[0,B^4]$, not a complete base-$B$
digit box. Its extra endpoint can be retained with four pending bits;
the resulting transfer has at most $112$ states.

This is an ordinary arithmetic algorithm, not a claimed implementation
or a Lean complexity theorem. It counts a supplied run. The separate
[boundary-support construction](bit-reversed-boundary-support.md)
must establish which coefficient arrays can actually be prescribed
independently in a group of the multiplication network.

The supporting [BoundedCarryRun finite core](bounded-carry-run-formalization.md)
checks the inclusive coefficient alphabet, actual floor-generated
carry bounds and telescope, the local-digit/global-word equivalences,
and the six-carry column bound. The 112-state counting construction,
its integer multiplicities, sampling and all bit costs below remain
ordinary proofs; they are not attributed to that finite core.

## 1. Exact run interface

Let $B\ge4$ and $A\ge1$ be integers, and put $H=2B^4$. Input digits
$d_0,\ldots,d_{A-1}$ satisfy $0\le d_i<B$. A run consists of

$$
0\le\kappa_0<H,\qquad 0\le c_i\le B^4\quad(0\le i<A),
$$

with the deterministic recursion

$$
\kappa_{i+1}=\left\lfloor\frac{\kappa_i+c_i}{B}\right\rfloor,
\qquad (\kappa_i+c_i)\bmod B=d_i.
$$

The incoming carry may instead be pinned to zero. Independently, the
outgoing carry may be free or pinned to zero. A free carry always has
the original range $[0,H)$.

The algorithm returns the exact number $C$ of compatible tuples
$(\kappa_0,c_0,\ldots,c_{A-1})$, and samples one uniformly in expected
polynomial time. Its bit cost is polynomial in $A+\log B$ and in the
written input length; it never loops over the numerical alphabet size
$B$. In the application $B=2^L$, this is polynomial in $A+L$.

All four choices of endpoint pins have a compatible run: take
$\kappa_0=0$ and $c_i=d_i$. Thus $C\ge1$. Also

$$
C\le H(B^4+1)^A,
$$

so its binary length is $O((A+1)\log B)$.

### Carries and the global equality

The upper carry bound is automatic. If $\kappa<H$ and $c\le B^4$,
then

$$
\kappa+c<3B^4\le BH,
\qquad \left\lfloor\frac{\kappa+c}{B}\right\rfloor<H.
$$

Set

$$
D=\sum_{i<A}d_iB^i,\qquad
V=\kappa_0+\sum_{i<A}c_iB^i.
$$

Multiplying each carry equation by $B^i$ and summing gives

$$
V=D+B^A\kappa_A.
$$

Conversely, the division recursion produces the base-$B$ digits of
$V$ in its first $A$ positions. Hence the local digit checks are
equivalent to $V\equiv D\pmod {B^A}$. With the outgoing carry pinned
to zero, they are equivalent to $V=D$. There is no extra hidden
intermediate-carry filter: all intermediate carries lie in $[0,H)$
by the preceding bound.

## 2. An exact digit encoding with a bounded number of live variables

Each coefficient has a unique representation of one of two types:

$$
\begin{aligned}
e_i=0 &: \quad c_i=\sum_{r=0}^3 x_{i,r}B^r,
                    \quad 0\le x_{i,r}<B,\\
e_i=1 &: \quad c_i=B^4,
                    \quad x_{i,0}=\cdots=x_{i,3}=0.
\end{aligned}
$$

Thus $e_i$ is an endpoint flag. The four ordinary digits contribute
in columns $i,\ldots,i+3$ of $V$, while the flag contributes $1$ in
column $i+4$. An incoming free carry has four ordinary digits and
one top digit $u\in\{0,1\}$:

$$
\kappa_0=\sum_{r=0}^3 b_rB^r+uB^4,
\qquad 0\le b_r<B.
$$

For an incoming zero pin, all these digits are zero. This encoding
is bijective, including the coefficient $B^4$ and the largest
allowed incoming carry $2B^4-1$.

Process the columns of $V$ in increasing order. Before column $j$,
the state consists of an arithmetic column carry $t$ and the four
pending endpoint flags

$$
(t,e_{j-4},e_{j-3},e_{j-2},e_{j-1}).
$$

Flags outside $0,\ldots,A-1$ are zero. If $j<A$, choose the new
flag $e_j\in\{0,1\}$; otherwise set it to zero. The ordinary
coefficient digits active in this column have indices

$$
\max(0,j-3)\le i\le\min(A-1,j),\qquad e_i=0.
$$

There are at most four such digits. Add one incoming-carry digit
when that carry is free and $0\le j<4$. Denote the resulting number
of free ordinary digits by $r_j\le5$. At column $4$, choose the top
incoming digit $u\in\{0,1\}$ if the incoming carry is free; elsewhere
its contribution is zero. Let $u_j$ denote that contribution.

The column total is

$$
t+e_{j-4}+u_j+x_1+\cdots+x_{r_j},
\qquad 0\le x_i<B.
$$

The new arithmetic carry is its quotient by $B$. It always lies in
$\{0,\ldots,6\}$: from $t\le6$ the total is at most

$$
6+2+5(B-1)=5B+3<7B.
$$

It is nonnegative. The initial carry is zero, so induction proves
the bound at every column. There are therefore at most
$7\cdot2^4=112$ states. This is the arithmetic carry in the digit
counter; it is distinct from the original run carry $\kappa_i$.

## 3. Explicit integer transition weights

For $r\ge1$, let $E_r(S)$ count labeled tuples of $r$ integers in
$[0,B)$ whose sum is exactly $S$, and let $F_r(U)$ count those with
sum at most $U$. Inclusion-exclusion on the violated upper bounds,
after subtracting $B$ from each selected coordinate, gives

$$
E_r(S)=\sum_{v=0}^r(-1)^v\binom rv
                   \binom{S-vB+r-1}{r-1},
$$

$$
F_r(U)=\sum_{v=0}^r(-1)^v\binom rv
                   \binom{U-vB+r}{r}.
$$

Here a binomial is zero when its upper argument is smaller than its
nonnegative lower argument. The formulas follow from the elementary
stars-and-bars counts for an unrestricted nonnegative tuple, with a
slack coordinate in the cumulative case. For $r=0$, use
$E_0(S)=[S=0]$ and $F_0(U)=[U\ge0]$.

Only $r\le5$ is used. These are fixed-length sums of fixed-degree
integer products divided by fixed factorials, so all their values
are acquired in polynomial bit work, including negative arguments.

Fix an old state, a permitted new endpoint flag, a permitted top
incoming digit and a proposed next carry $t'\in\{0,\ldots,6\}$.
Write $a=t+e_{j-4}+u_j$. The new flag queue is the old queue shifted
left with $e_j$ appended. The transition multiplicity is as follows:

* If $j<A$, the required digit is $d_j$, and the weight is
  $E_{r_j}(d_j+Bt'-a)$.
* If $j\ge A$ and the final carry is pinned to zero, the required
  digit is zero, and the weight is $E_{r_j}(Bt'-a)$.
* If $j\ge A$ and the final carry is free, the digit is unrestricted,
  and the weight is
  $F_{r_j}(Bt'+B-1-a)-F_{r_j}(Bt'-1-a)$.

Sum multiplicities when distinct permitted auxiliary choices lead
to the same pair of states. In the unrestricted case every digit
tuple produces exactly one omitted output digit; it is not counted
an additional $B$ times.

Initialize the count at state $(0,0,0,0,0)$ to one and every other
state to zero. Multiply these finite integer transition matrices for
columns $j=0,\ldots,A+4$, and read the final count at
$(0,0,0,0,0)$.

This final zero state loses no valid assignment. The largest
coefficient endpoint is in column $A+3$, and the incoming carry ends
in column $4$. Moreover

$$
V<2B^4+B^4\frac{B^A}{B-1}<B^{A+5}
$$

for $A\ge1$ and $B\ge4$. Thus all nonzero digits have been processed
by the end of column $A+4$. The flag queue has also been flushed.
For a free final carry, the low-$A$ constraints are exactly the run
congruence; for a zero pin, all higher digits are additionally zero,
so the full equality is enforced.

Every coefficient/carry tuple has exactly one endpoint-flag encoding,
one sequence of arithmetic carries and one choice of ordinary digits.
Conversely, every counted path reconstructs exactly such a tuple.
The matrix count is therefore the exact run count $C$, with no
unproved recurrence or supplied counting oracle.

There are $A+5$ columns and a constant number of states and auxiliary
choices. Every partial count is at most the number of partial
assignments, bounded by $H(B^4+1)^A$. The same bound applies to a
suffix count from a fixed state: its choices specify only a subset
of the flags and digits of an unconstrained full tuple. All arithmetic therefore uses
$O((A+1)\log B)$ bits, and total deterministic bit work is polynomial
in $A+\log B$.

## 4. Uniform sampling without scanning an alphabet

Store suffix counts for this same transfer. At each column, select
an auxiliary choice and next state with probability proportional to
its transition multiplicity times its suffix count. Then select a
uniform ordinary-digit tuple counted by that transition. This yields
the uniform distribution on all compatible full tuples, because
each complete tuple has one encoded path.

Both operations use exact integer ranks. A uniform rank in
$\{0,\ldots,H_0-1\}$ is generated by drawing
$\lceil\log_2H_0\rceil$ bits and rejecting ranks at least $H_0$.
For $H_0>1$ acceptance exceeds $1/2$; $H_0=1$ is deterministic.
All rank lengths are polynomially bounded by the preceding count
bound.

To unrank a digit tuple, count prefixes such as $x_1\le v$. For
arbitrary positive coordinate lengths $b_1,\ldots,b_r$, the same
inclusion-exclusion gives

$$
\#\{0\le x_i<b_i:\ \sum_i x_i\le U\}
=\sum_{J\subseteq\{1,\ldots,r\}}(-1)^{|J|}
       \binom{U-\sum_{i\in J}b_i+r}{r}.
$$

Exact-sum counts are consecutive differences. Setting $b_1=v+1$
and the remaining lengths to $B$ counts the needed prefix. After
fixing a coordinate, subtract its value from the required exact sum
or sum interval and continue. There are at most five coordinates,
and each uses $O(\log B)$ binary-search queries to these fixed-size
formulas. The unrestricted high-column transition uses a sum
interval; its prefix counts are the difference of two cumulative
counts. No step scans $B$ possibilities.

The sampled digits and flags reconstruct all coefficients and the
incoming carry. The original carry sequence and outgoing carry are
then computed by the division recursion and satisfy their stated
ranges and pins. Total expected sampling work is polynomial in the
input size, and the randomness is exact rather than an approximation
to a desired distribution.

## 5. Prescribed coefficient slots

An arbitrary supplied subset of the coefficient slots may be fixed
to specified values in $[0,B^4]$. For each such slot, fix its unique
endpoint flag and its four ordinary digits in Section 2. At each
column, add its fixed ordinary digit to the known offset $a$ rather
than counting that digit among the $r_j$ free coordinates. Its
endpoint flag is still emitted in its fourth later column.

The same state space suffices. Fixed and free ordinary digits
together still occupy at most five slots per column, so their total
is at most $5(B-1)$ and the arithmetic carry remains at most six.
The same inclusion-exclusion formulas count the remaining free
digits. Exact count and uniform conditional sampling therefore have
the same polynomial bit bound. This variant may have count zero;
the algorithm returns that result and does not attempt to sample an
empty set.

This extension prices a run after actual coefficient values have
been supplied. If those coefficients depend on other still-unsummed
variables, it does not acquire the sum of these conditional counts
over those variables.

## 6. Scope of the acquired operation

The counter also handles a list of independent runs by multiplying
their exact counts and sampling them independently. Its cost is
polynomial in the total written digit length and in $\log B$.

In a general tensor grouping, transform constraints may correlate
coefficients in different runs. Those constraints cannot be discarded
merely because the scalar run counter is efficient. The repaired
grouping in the linked support note proves a separate invertible
map that makes all owned carry coefficients independently selectable.
Only after that proof does the run counter give the actual one-side
support size and sampler. Neither result evaluates the intersection
of the two supports or the global marked factor moment.
