# One public pool for a broader range of rational parents

The actual top-parent proof extends from $(Y_0,2Y_0]$ to
every dyadic band between $Y_0^{1/4}$ and $2Y_0$, using the
same public environment, raw field pool, top search box and
algebraic cutoff $Y_1$. With probability $1-o(1)$, one pool
simultaneously covers at least three quarters of the eligible
parents in every such band.

This supplies good rational parents for broader private shapes.
It does not identify internal root-conditioned prime ideals
with rational parents, and does not assume that a smooth
marginal already has the needed parent distribution.
The broader shape count is a separate arithmetic input.

The source is the November 26, 2026
[multilevel manuscript](https://crypto.sjtu.edu.cn/factoring.pdf),
SHA-256
2b534eaf77fb2b9712018879059d8d4667c40c0a4adf2fff90efc22fb356cfc9.
We use its actual Proposition B.1 proof, Proposition B.13,
Theorem B.17 and Proposition 4.2, together with the acquired
[top-count second moment](top-pool-second-moment.md).
The [retuned parameters](rational-character-range-retuning.md)
are kept throughout.

## 1. A predetermined family of rational top bands

Work with any odd, non-perfect-power input remaining after
the source preprocessing, with no prime divisor at most $B$.
The estimates are uniform in this fixed input; no semiprime
hypothesis is used. All proper-factor exits are retained.

Write

$$
 U=Y_0=2^{e_0},\quad V=U^6,\quad x=MV/8,\quad y=Y_1,
 \quad \Lambda_b=(\log2)dm_b.
$$

Take all integer $e$ with $\lceil e_0/4\rceil\le e\le e_0$,
put $P=2^e$, and let

$$
 \mathcal J_P=\{p:P<p\le2P,\ p\text{ prime},\ p\nmid N\},
 \qquad L_P=|\mathcal J_P|.
$$

There are $K=O(e_0)=O(n)$ bands. Their endpoints are fixed
before the environment or fields are drawn. They cover the
aligned range $(2^{\lceil e_0/4\rceil},2U]$; no partial bottom
band is needed.

The actual cutoff recursion has

$$
             \frac{\log y}{\log U}\longrightarrow\frac1{4097}.
$$

Consequently $B<y<U^{1/4}$ eventually. In particular every
new parent is still strictly larger than every first child
prime. No new internal layer or equal-prime exception is
introduced.

The executable initialization explicitly tests
$e_1<\lceil e_0/4\rceil$, equivalently
$Y_1<2^{\lceil e_0/4\rceil}$. A failed guard invokes the
existing persistent finite backup. The test uses only the
acquired integer exponents and eventually passes; no analytic
threshold is an input to the program.

For $p\in\mathcal J_P$, define the rational cofactor set and
its normalized density by

$$
 \mathcal A_p^{\rm num}
   =[x/(2p),x/p]\cap\mathcal S_B,\qquad
 \rho_p=\frac{p|\mathcal A_p^{\rm num}|}{x}.
$$

Let $\rho_{*,P}=\min_{p\in\mathcal J_P}\rho_p$ and
$\rho_{\mathcal J,P}=\sum_{p\in\mathcal J_P}\rho_p/p$.
The primary fixed-ratio prime supply and the same smooth-number
comparisons used in Corollary B.2 give, uniformly in these bands,

$$
 L_P\asymp\frac P{\log P},\qquad
 \rho_p\asymp\rho_{*,P},\qquad
 \rho_{\mathcal J,P}\asymp\frac{L_P\rho_{*,P}}P.
$$

All the rational cofactor logarithms lie between fixed positive
multiples of $\log M$, and
$\log(x/p)\le\log M+6\log U\le(2+o(1))d\Lambda_b$.
Thus the calculation in Corollary B.2 retains its original
rational bound
$\rho_{*,P},\rho_{\mathcal J,P}\ge\exp(-\Lambda_b)$
eventually. The factor $\log P$ costs only $O(\log n)$
in the exponent. Removing prime divisors of $N$ is negligible
uniformly because $P\ge U^{1/4}$.

## 2. The rational point counts with their actual errors

For a fixed environment $g=(r,Q)$, let $\mathcal A_p(g)$ be
the source's primitive top points in the unchanged box:

$$
 V/2<b\le3V/4,\qquad
 rb-Qa=p\,n_s,\quad n_s\in\mathcal A_p^{\rm num},
 \qquad P^-(b)>B,\quad p\nmid b.
$$

As in the source, the numerator interval forces
$V/8\le a\le2V/3$ and $0<a<b$. The last restriction and the
smooth--rough decomposition make the points primitive.
It is an explicit arithmetic predicate, not a smoothness
oracle supplied without its tests.

The individual-parent proof on pages 40--41 applies with
the new band size $P$. For a fixed parent its relative
failure bound is

$$
 \frac{C\log M\log B}{\rho_p}
             \left(\frac p{V^2}+\frac1M\right).
$$

Union over its band gives the valid looser bound

$$
 \epsilon_{{\rm ind},P}
 \ll\frac{\log M\log B}{\rho_{*,P}}
                 \left(\frac{P^2}{V^2}+\frac P M\right).
$$

For the aggregate at an admissible first child $(q,t)$,
$B<q\le y$, put

$$
 \mathcal A^{(P)}_{q,t}(g)
   =\bigcup_{p\in\mathcal J_P}
       \{(a,b)\in\mathcal A_p(g):a\equiv tb\pmod q\}.
$$

Here $t\ne rQ^{-1}\pmod q$. Every rational numerator has
exactly one prime above $B$, appearing once. The sets
$p\mathcal A_p^{\rm num}$ are disjoint. In the convolution
used in the proof of (B.15), their multiplicity is at most

$$
 \kappa_P=\max\left(1,
       \left\lfloor\frac{\log(xV)}{\log P}\right\rfloor\right)
       =O_\kappa(1).
$$

Indeed its smooth part determines $n_s$, and only the parent
prime divisor of the product remains to be chosen. The same
large-sieve proof, summed over child primes and their numerical
roots, gives

$$
 \epsilon_{{\rm agg},P}
 \ll\frac{\kappa_P\log M\log B}{\rho_{\mathcal J,P}}
                  \left(\frac{y^4}{V^2}+\frac{y^4}{M}\right).
$$

No parent is a child, since $q\le y<P<p$. Before imposing
primitivity use the common denominator set with $q\nmid b$.
A nonprimitive aggregate point has $p\mid b$ and $p\mid a$.
The proof of (B.21), with $P$ replacing the old parent scale,
bounds the number discarded by

$$
 C\left(\frac{V^2}{qP\log P}
           +\frac V{\log P}+\frac P{\log P}\right).
$$

Its ratio to the aggregate main term is at most a constant
multiple of

$$
 \frac{\log B}{\rho_{*,P}}
             \left(\frac1P+\frac yV+\frac{yP}{V^2}\right)=o(1).
$$

Thus, on the resulting event, the actual primitive counts are

$$
 |\mathcal A_p(g)|\asymp
          \frac{V^2\rho_p}{p\log B},\qquad
 |\mathcal A^{(P)}_{q,t}(g)|\asymp
          \frac{V^2\rho_{\mathcal J,P}}{q\log B}.
$$

These are precisely the individual and aggregate inputs needed
by the top-parent proof. They are not consequences of the old
internal good-label theorem.

All errors are uniform and summable. Since $P\ge U^{1/4}$,
$P,y\le U$, $V=U^6$, and
$\log M=(2\kappa+o(1))\log U$, the new error terms are
$\exp(-c\log U+O(\Lambda_b+\log n))$ for fixed $c>0$.
Also $\log U/\Lambda_b\to\infty$. Intersecting these $O(n)$
events with the original common environment event therefore
adds an asymptotically negligible failure probability.
No environment is selected using a recursive bad-mass statistic.

## 3. Normalize each band before taking incoming incidences

Keep the original raw field law $\nu_g$ and the same one-value
envelope $X_0=16(d+2)hM V^d$, where $h=2H+1$.
Use the notation

$$
 T_0=\frac{V^2}{\log B},\qquad
 c_0=\widehat\rho(2X_0,y),\qquad
 c_q=\widehat\rho(2X_0/q,y).
$$

For each new parent define the actual raw count and mean

$$
 Z_p(F)=\sum_{P'\in\mathcal A_p(g)}
             {\bf1}_{\,0<|F(P')|\in\mathcal S_y},\qquad
 \tau_p(g)=\mathbb E_{\nu_g} Z_p.
$$

The ordinary one-point value law gives

$$
 \tau_p(g)\asymp T_0\rho_pc_0/p.
$$

Give the parents of one band total weight one. The literal
point weight in its incoming incidence count is

$$
 u_{P'}(g)=\frac1{L_P\tau_{p(P')}(g)}
       \asymp\frac P{L_PT_0\rho_{*,P}c_0}.
$$

For an admissible child root, $q\nmid G(P')$: its only rational
prime factor above $B$ is the parent $p>y\ge q$. Primitivity
also gives $q\nmid b(P')$. The original single-root value laws
therefore apply without a new conditioning event.

The exact reordering of formal incidences is

$$
 H^{(P)}_{q,t}
   =\sum_{P'\in\mathcal A^{(P)}_{q,t}(g)}
       u_{P'}(g)\,
       {\bf1}_{\,0<|F(P')|/q\in\mathcal S_y}
$$

on the child-root event. The aggregate count cancels the
parent-band scale:

$$
 \sum_{P'\in\mathcal A^{(P)}_{q,t}(g)}u_{P'}(g)
 \asymp
 \frac P{L_PT_0\rho_{*,P}c_0}
       \frac{T_0\rho_{\mathcal J,P}}q
 \asymp\frac1{qc_0}.
$$

Consequently the actual conditional mean satisfies

$$
 a^{(P)}_1(g,q,t)
   =\mathbb E[H^{(P)}_{q,t}\mid g,R_{q,t}]
   \asymp\frac{c_q}{qc_0}\asymp q^{\gamma_0-1},
 \qquad \gamma_0=1-\beta(2X_0,y)\in[0,1).
$$

The constants are uniform in the band. The deterministic
profile is the same as in Proposition B.13, not a profile
estimated from successful searches.

The ordinary two-point estimate gives the same incoming
second moment $D^C$ after normalization. Its diagonal term
is absorbed by

$$
 \frac{a^{(P)}_1}{u_{\max}}
       \gg \frac{V^2\rho_{\mathcal J,P}c_q}{q\log B}
       \ge \exp(c'\Lambda_b)
$$

uniformly, since $q\le y\le U$ and $\log U\gg\Lambda_b$.
For the raw top count, the unconditioned two-point proof in
the top-count companion applies at the same point box,
coefficient window and smoothness cutoff. Hence

$$
 \mathbb E Z_p^2\le\tau_p+D^C\tau_p^2,\qquad
                    0\le Z_p\le U_N\tau_p,
 \quad \log U_N=O(\Lambda_b).
$$

Here $U_N$ denotes the count ceiling, not the scale $U=Y_0$.
The raw coefficient law precedes field acceptance and private
roots in all these statements.

## 4. Simultaneous good-parent sets in the same pool

Theorem B.17 starts from the profile just derived. Its positive
branch sums, pass-throughs and complete-band measure comparison
give the same polynomial incoming constants through the original
internal levels. No level has been added. The ordinary bad-state
tail remains valid under the enlarged common environment event:
restricting to it costs at most the reciprocal of its retained
probability, which tends to one. The environment is still drawn
before fields and is not postselected by descendant success.

Thus the normalized deleted-candidate loss in each new band
is at most the same uniformly superpolynomially small
$\theta_N$, up to fixed and polynomial factors already allowed
by the source. Field-rejection loss still uses the deterministic
ceiling $U_N$, rather than an independence assumption.

Draw the unchanged pool of $J=2^{m_b^2}$ independent raw slots
conditional on the environment. For each band separately use
the actual accepted-slot indicator $A_a$, the raw counts
$Z_{p,a}$, and the counts $D_{p,a}$ whose required children are
good. Proposition 4.2 and the improved raw second moment give
failure at most

$$
             \frac{128D^C}{J}
                       +32(\theta_N+U_N\rho)
$$

for that band's coverage statement, where $\rho$ is the original
rejection-without-factor bound. On success at least three
quarters of its parent primes satisfy

$$
 \sum_a A_aD_{p,a}\ge J\tau_p/2,\qquad
 \sum_a A_aZ_{p,a}\le5J\tau_p/4.
$$

Union over $K=O(n)$ bands gives total failure at most

$$
 \epsilon_{\mathcal G,\rm broad}
       +K\left(\frac{128D^C}{J}
                       +32(\theta_N+U_N\rho)\right)=o(1).
$$

The same field slots serve all bands. Independence between
band events is neither asserted nor needed. The existing pool
is quasipolynomial in $n$ and already fully priced; it dominates
every fixed polynomial needed for this union. No additional
slots or prime lists are allocated by this argument.

The good sets are determined by the public pool before private
roots are sampled. As in the original source, the algorithm
need not recognize or enumerate them. Their actual count and
deletion inequalities justify its capped search for any parent
which belongs to those sets.

## 5. The changed acceptance test and its paid interfaces

Keep the original definition of $k=\kappa d$ and $Y_0$.
One can now allow each factored absolute coordinate of a
primitive initial shape to contain at most $2k$ distinct
primes in the aligned broad range of Section 1, instead of
at most $k$ primes in $(Y_0,2Y_0]$. The empty product is
still allowed. Unit and proper-gcd checks are retained.

This tests the actual complete factor lists obtained by the
same smaller-input calls. It does not sample a factored shape
or supply its private modular root for free. The canonical
shortest-vector bound and the verified coordinate cap
$\lceil\sqrt{2N}\rceil$ are unchanged.

There are at most $4k$ top requests per accepted shape.
Each uses the old box, cutoff $Y_1$, field distribution and
numerical proposal predicates. In particular a $Y_1$-smooth
value cannot contain its larger parent prime. The existing
search error $\epsilon_s=1/(16kM_c)$ gives a joint failure
at most $4k\epsilon_s\le1/4$ for these requests.
The original proposal-density cap is retained: its rational
loss uses the same exponent-one bound from Section 1, and
its algebraic value distribution and cutoff are unchanged.
The same root-conditioned internal model handles their
descendants.

The raw value bound and numerical child cap
$\lceil N^{1/1471}\rceil$ do not change, because the fields
and point box have not changed. Neither does $M_c=n+1$.
The safe search-state and retained-atom caps replace their
top prefactor $2k$ by $4k$; their depth and branching
formulas are otherwise unchanged. All norm expansion,
character generation, denominator tests and reconstruction
are still charged by the existing certificate formulas.

If the old private-shape attempt cap is kept, the original
narrow shapes remain in the accepted family and preserve
the previous success lower bound. To use a better attempt
cap, a separate count of the new shapes and its exact
conditional source law must first be supplied. No new
complete leading constant is claimed here.

Every added selection uses only the public square, public
factor lists and independent public computation. Conditional
on that full record, the saved private roots retain their
original complete fibers. Coverage, shape probability and
subsequent recursive success are distinct assertions; this
note proves the first with the stated unchanged source costs.
