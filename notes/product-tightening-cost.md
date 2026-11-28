# Product tightening must not hide endpoint trial division

Exact product-range tightening is sound, but iterating it to a fixed point
is not automatically polynomial in the input bit length. The following
endpoint identities expose the cost and justify the prescribed policy:
perform one simultaneous tightening at a width, and repeat local
normalization only after a strict modulus-width decrease.

These are analytical statements. No new numerical producer calls or
experiments are reported here. They concern a specified interval rule,
not a lower bound on arbitrary factorization or shared residual methods.

## 1. Two exact odd-endpoint identities

For a real number $x\ge1$, write $\lfloor x\rfloor_{\rm odd}$ for
the greatest positive odd integer at most $x$, and
$\lceil x\rceil_{\rm odd}$ for the least positive odd integer at
least $x$. Let $N$ be a positive odd integer and let $a$ be positive odd
with $a^2\le N$.

Put $q=\lfloor N/a\rfloor_{\rm odd}$. Since $a\le N/a$ and $a$
is odd, $q\ge a$. There is an even remainder $r$ such that

$$
 N=aq+r,\qquad 0\le r<2a.
$$

The remainder is zero exactly when $a\mid N$: an integral quotient of
two odd integers is odd. If it is nonzero, then

$$
 a<\frac Nq=a+\frac rq<a+2.
$$

Therefore

$$
 \boxed{\left\lceil\frac{N}{\lfloor N/a\rfloor_{\rm odd}}
                     \right\rceil_{\rm odd}
       =\begin{cases}a,&a\mid N,\\a+2,&a\nmid N.\end{cases}}
$$

Dually, put $q=\lceil N/a\rceil_{\rm odd}$. Again $q\ge a$, and
$N=aq-r$ for an even $0\le r<2a$. The same argument gives

$$
 \boxed{\left\lfloor\frac{N}{\lceil N/a\rceil_{\rm odd}}
                    \right\rfloor_{\rm odd}
       =\begin{cases}a,&a\mid N,\\a-2,&a\nmid N.\end{cases}}
$$

The nondivisor branch cannot arise at $a=1$, so its lower endpoint stays
positive. No factorization of $N$ was used in either identity.

Consequently, if a lower-factor interval has odd endpoints $l,u$ with
$3\le l\le u\le\sqrt N$, replacing the cofactor endpoints by

$$
 L=\lceil N/u\rceil_{\rm odd},\qquad
 U=\lfloor N/l\rfloor_{\rm odd}
$$

and propagating them back removes exactly the current lower odd word
when $l$ is a nondivisor, and exactly the current upper odd word when $u$
is a nondivisor. A divisor endpoint remains fixed. Thus a fixed-point
loop can implement endpoint trial division. For a distinct odd semiprime
$N=pq$ with $p<q$, $p$ is the only divisor in $[3,\sqrt N]$.
If an interval contains $p$ at least $d$ odd-word steps from both initial
endpoints, this rule needs at least $d$ endpoint-update rounds before a
divisor first becomes an endpoint. For a general odd integer the same
round bound requires every divisor in the interval to be that far from
both endpoints.

For example, under the conditional prime-spacing assumption
$N=pq$ with $2p\le q\le4p$, the smaller factor lies between
$\sqrt N/2$ and $\sqrt N/\sqrt2$. Both distances from the broad
endpoints $3$ and the largest odd word below $\sqrt N$ are then of
order $\sqrt N$. The assertion is about instances satisfying that
explicit spacing condition, not a prime-generation hypothesis supplied
to the algorithm.

Additional mask constraints can cut farther. In particular, these
identities do not say that every interval normalization changes endpoints
by only two: they apply when the cofactor bounds are the displayed
quotient bounds. Unions with gaps or separately acquired restrictions can
skip more candidates.

## 2. The broad initial box: one tightening loses only constant width

Take a distinct odd semiprime $N\ge256$, let
$n=\lceil\log_2N\rceil$, and put

$$
 m_0=n+\lceil n/2\rceil,\qquad M_0=2^{m_0},\qquad
 u=\lfloor\sqrt N\rfloor_{\rm odd}.
$$

The public initial box has odd operands $3\le a\le u$ and
$3\le b\le N-2$. Its maximum product is less than
$N^{3/2}<M_0$, so the unique congruent target in its product range is
$N$ itself. A true factor pair belongs to the box.

One simultaneous tightening leaves the first interval unchanged and
replaces the second by $[L,U]$ on odd words, where

$$
 L=\lceil N/u\rceil_{\rm odd},\qquad
 U=\lfloor N/3\rfloor_{\rm odd}.
$$

Its product span is $W=uU-3L$. With $t=\sqrt N\ge16$, we have
$u>t-2\ge t/2$, $U>N/3-2$ and $L<N/u+2$. Hence

$$
 W>\frac{N^{3/2}}6-8\sqrt N-6
        >\frac{N^{3/2}}{12},\qquad
 W<\frac{N^{3/2}}3.
$$

Let $Q$ be the least power of two strictly larger than $W$. Then

$$
 \frac{N^{3/2}}{12}<Q\le2W<\frac{2N^{3/2}}3.
$$

Also $N^{3/2}<M_0<4N^{3/2}$. Thus $Q<M_0$ and $M_0/Q<48$:
this first product-span normalization lowers the modulus width by at
least one and at most five bits. In particular it does not change the
leading $\tfrac32\log_2N$ scale. These bounds concern this broad initial
box and this one tightening, not every subsequently acquired residual.

## 3. A bound for the prescribed strict-width-only continuation

A stronger conditional statement controls the complete local continuation
of this same isolated initial box. Put

$$
 A=3+2m_0,
 \qquad\text{and suppose}\qquad \sqrt N\ge8A.
$$

Consider a normalizer that performs one simultaneous quotient tightening
per width, projects to the least power of two exceeding the tightened
product span when this strictly decreases width, and repeats only after
that strict decrease. Assume no additional masks, root-based readout,
new constraints, or fusion with other queries are introduced during this
local continuation. There can be at most $m_0$ tightening passes.

Write the odd endpoints after pass $j$ as $l_j,u_j,L_j,U_j$. A true
factor pair remains throughout. After the first pass, monotonicity gives

$$
 L_j=\lceil N/u_{j-1}\rceil_{\rm odd},\qquad
 U_j=\lfloor N/l_{j-1}\rfloor_{\rm odd}.
$$

The endpoint identities above imply that each later simultaneous pass
increases $l$ by at most two and decreases $u$ by at most two. Therefore,
for every $j\le m_0$,

$$
 l_j\le A,\qquad u_j>\sqrt N-A\ge\sqrt N/2,
 \qquad L_j<3\sqrt N,\qquad U_j>N/A-2.
$$

The product span obeys

$$
 W_j=u_jU_j-l_jL_j
  >\frac{N^{3/2}}{2A}-\sqrt N-3A\sqrt N
  \ge\frac{N^{3/2}}{4A}.
$$

Here $N\ge64A^2$ supplies the final inequality. In particular
$W_j>2N$ and $W_j>2\max(u_j,U_j)$ under the stated condition
(the weak equality endpoint is made strict by the preceding strict
bound). A newly selected modulus $Q_j>W_j$ therefore leaves both masks
below its half, with no wrapping or half-turn orientation. The numerator
remains the original integer $N$. These observations close the induction:
no unmentioned coordinate change invalidates the endpoint calculation.

If the last pass does not decrease width, its existing modulus still
exceeds its product span. Thus any unresolved terminal modulus satisfies

$$
 \boxed{\log_2 Q_{\rm terminal}
       >\tfrac32\log_2N-\log_2(4A).}
$$

If $a_0=(u-1)/2$ is the initial number of odd first-operand candidates,
no more than two candidates per pass disappear, so the terminal first
mask retains at least

$$
                         a_0-2m_0
$$

candidates. The cofactor mask is larger, and $Q_{\rm terminal}>2N$
makes the generic chart-leaf cap at least the first-mask cardinality.
Consequently the earlier generic leaf bound remains that cardinality,
of order $\sqrt N$, for this isolated continuation. This is a bound on
what the interval rule and generic chart estimate establish; it is not
a lower bound on actual chart nodes or a different exact evaluator.

The explicit hypothesis $\sqrt N\ge8(3+2m_0)$ is readily checked
from the public input size; it does not use the factors. The conclusion
explains why strict-width normalization can be polynomial to acquire
without yet yielding a polynomial-size terminal problem.

## 4. Cost rule for the shared normalizer

One interval-union pass can read the supplied masks, obtain extrema,
exclude impossible product ranges, tighten once, and acquire a projected
modulus with polynomial work in the operand widths and supplied piece
counts. Every pass and every generated piece must be charged.

A local loop repeats only after a strict positive integer width decrease,
so it has at most the initial width many passes. A coefficient-only
change to an already normalized query must not silently restart a
same-width fixed-point tightening loop. Conversely, a genuine lower-width
fusion creates a new query that requires its own charged normalization.

This rule does not bound the number of distinct queries in a shared
computation. Numerator-lift fusion, duplicate cancellation, new masks and
joint contractions may have effects absent from the isolated-box theorem.
Their total acquisition and terminal-evaluation work require the separate
visited-work analysis. The present result protects that analysis from an
unbounded endpoint search hidden inside a claimed polynomial node cost.
