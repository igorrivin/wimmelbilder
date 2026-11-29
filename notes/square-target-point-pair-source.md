# Acquiring compatible points for square-cofactor targets

The [square-target source](planted-parent-root-gate.md) needs an odd
determinant with exactly one factor of its common parent prime, but
does not need its remaining factor to be smooth. Those point pairs
can be acquired at the retained rational-point rate. Two fixed
rectangles give separated slopes; opposite numerator-coordinate
parities make the determinant odd; a geometric lattice count removes
its extra parent valuation. No independence of arithmetic predicates
is assumed.

The [Lean companion](point-pair-arithmetic-formalization.md) checks the
literal rectangle separation, determinant parity and divisibility,
higher-valuation residue criterion, and finite bad-box count. The
smoothness estimates, common environment and sampler costs below
remain ordinary proofs.

This is an extension of the actual rational-point argument in
Proposition B.1, pages 38--41, of the pinned November 26, 2026
[multilevel source](https://crypto.sjtu.edu.cn/factoring.pdf), SHA-256
2b534eaf77fb2b9712018879059d8d4667c40c0a4adf2fff90efc22fb356cfc9.
It uses the [retained parameters](rational-character-range-retuning.md).
The resulting cost is the old rational acquisition cost, which is
not asserted to be polynomial in $\log N$. The new conditioned fields
still need their own joint relation and rank analysis.

## 1. Fixed rational rectangles and parities

Use the actual internal-parent data

$$
 g=(r,Q),\quad 3M/4<Q\le M,\quad M/2<r\le3M/4,
 \quad B\le y<\ell\le Y,\quad V=Y^6,
$$

where $Q,\ell$ are odd primes, $\ell\nmid NQ$ and
$r-Qs\ne0\pmod\ell$. Retain the source's finite geometry guards,
including $3V/4<Q$. Write the positive rational numerator as
$t=rb-Qa=-G(a,b)$. The required smoothness and roughness predicates
are $t\in\mathcal S_B$ and $P^-(b)>B$.

Define two eligible sets $\mathcal A_1,\mathcal A_2$ by

$$
 \frac{5V}{8}<b_i\le\frac{21V}{32},\qquad
 a_i\equiv sb_i\pmod\ell,
 \qquad a_1\equiv0\pmod2,\quad a_2\equiv1\pmod2,
$$

and the respective numerator intervals

$$
 \frac{MV}{16}<t_1\le\frac{5MV}{64},\qquad
 \frac{7MV}{64}<t_2\le\frac{MV}{8}.
$$

Also require $t_i$ to be $B$-smooth and $b_i$ to be $B$-rough.
These rectangles lie inside the original search box. Smoothness and
roughness give $\gcd(t_i,b_i)=1$; since $b_i<Q$, the point is
primitive. Admissibility then gives $\ell\nmid b_i$. The original
box bounds give $0<a_i/b_i\le11/12$.

The explicit narrower rectangles give

$$
 \frac{t_1}{b_1}\le\frac M8,
 \qquad \frac{t_2}{b_2}>\frac M6,
 \qquad
 \frac{a_1}{b_1}-\frac{a_2}{b_2}>\frac{M}{24Q}\ge\frac1{24}.
$$

Thus the required separation $1/128$ holds without a random
separation gate. Both denominators are odd because $B\ge2$.
The oriented determinant

$$
                       D=a_1b_2-a_2b_1
$$

is positive and odd, and the common parent congruence gives
$\ell\mid D$. The only remaining determinant test is
$\ell^2\nmid D$.

## 2. The constant enlargement of the common environment event

Put $x=MV/8$ and retain the actual whole-interval rational density

$$
 \rho=\frac{|(x/2,x]\cap\mathcal S_B|}{x}.
$$

Each of the two numerator intervals has length $x/8$ and fixed
positive endpoint ratios. For either interval $I=(u,u+v]$, its
even smooth count is exactly

$$
                  \Psi((u+v)/2,B)-\Psi(u/2,B),
$$

and its odd smooth count is the full interval count minus this
quantity. Source (B.26)--(B.27) and the proof of Lemma B.5 apply
at these rational scales: $\log x/\log B=\Theta(d)$, the saddle
is $1-o(1)$, and the fixed relative interval lengths exceed
$B^{-5/12}$. Both parity counts are consequently
$\asymp\rho MV$, with uniform fixed comparison constants.
This is the elementary factor-two restriction already used by the
source, not a smooth-number theorem for a growing modulus.

Because $Q$ and $b$ are odd, $a\equiv\varepsilon\pmod2$ is
equivalent to $t\equiv r-\varepsilon\pmod2$. Use both fixed
numerator parity sets in the source's ratio convolution, splitting
the sampled $r$ according to its parity. The sequences used in the
large sieve are still independent of the summation prime $Q$.

More explicitly, for a selected numerator set $\mathcal T$ and
the narrow rough denominator set $\mathcal B$, retain every
character modulo $\ell$ in the main term (B.18):

$$
 L_Q(v)=\frac1{Q-1}\sum_{t\in\mathcal T}
                    J(tv^{-1}\bmod\ell),\qquad
 J(u)=|\{b\in\mathcal B:b\equiv u\pmod\ell\}|.
$$

The same linear sieve (B.17), on an interval of length $V/32$,
gives $J(u)\asymp V/(\ell\log B)$ for every nonzero residue,
under the retained small-error guard
$\ell B^3\log B/V=o(1)$. Thus

$$
              L_Q(v)\asymp\frac{\rho V^2}{\ell\log B}.
$$

For $c_m=|\{(t,b)\in\mathcal T\times\mathcal B:tb=m\}|$,
the complete smooth part of $m$ determines $t$, so still $c_m\le1$.
Restricting $t$ by parity does not change this fact. Equations
(B.19)--(B.20) therefore give the same relative failure estimate
for each fixed numerical root $s$:

$$
 \Pr_g\left(\text{the required count fails at }(\ell,s)\right)
 \le \frac{C\log M\log B}{\rho}\,
                   \ell^2(1/V^2+1/M).
$$

The event includes the admissibility indicator, exactly as in the
original proof. Summing over roots and parent primes, and over the
constant number of rectangles and numerator parities, gives

$$
 \varepsilon_{\rm pair}(Y)
 \le\frac{C\log M\log B}{\rho}
                      (Y^4/V^2+Y^4/M).
$$

The fixed extra tests can be intersected with the original common
good event. On the enlarged good event, simultaneously for both
sets and every admissible $B<\ell\le Y$,

$$
 c\frac{\rho V^2}{\ell\log B}
       \le |\mathcal A_i|\le
 C\frac{\rho V^2}{\ell\log B}.
$$

The same construction is made at every retained internal level.
The additional failure probability is at most the sum of the
displayed errors over those levels. Corollary B.2's actual range
checks apply unchanged: $\rho\ge\exp(-\Lambda_b)$,
$\Lambda_b=(\log2)dm_b$, $B=\exp(100\Lambda_b)$,
$V=Y^6$, and the $Y^4/M$ term has the original margin.
Consequently that sum is $o(1)$ with the same exponential-scale
margin as the source's internal environment estimate. Only fixed
multipliers have been added. The statement is uniform in every
preprocessed odd input and every active parent, and also covers
the auxiliary $B<\ell\le Y$ labels before their active-range
restriction. No rational top parent is relabeled as an internal one.

## 3. Extra parent valuation has negligible conditional mass

Fix any $P_1\in\mathcal A_1$. Since $\ell\nmid b_1$, the
condition $\ell^2\mid D$ forces

$$
          a_2\equiv (a_1b_1^{-1}\bmod\ell^2)b_2
                                                       \pmod{\ell^2}.
$$

Ignoring all eligibility predicates only increases the count.
There are $O(V)$ denominators and at most $O(V/\ell^2+1)$
numerators for each. Thus the number of bad second points is at
most $C(V^2/\ell^2+V)$. On the enlarged good event, division by
the acquired lower count estimate yields, uniformly in $P_1$,

$$
 \frac{|\{P_2\in\mathcal A_2:\ell^2\mid D\}|}{|\mathcal A_2|}
 \le \frac{C\log B}{\rho}
                     \left(\frac1\ell+\frac\ell V\right)
 \le C\log B\,e^{\Lambda_b}(B^{-1}+B^{-5})=o(1).
$$

Here $\ell>B$, $\ell\le Y$, and $V=Y^6$ give the last
inequality. This proof uses a geometric upper bound and the actual
eligible-set lower bound, not independence of smoothness, roughness
and determinant divisibility. In particular the determinant gate
accepts at least one half eventually, for every fixed first point.

Draw independent uniform points in $\mathcal A_1$ and
$\mathcal A_2$. If the determinant test fails, redraw the entire
pair. The returned pair is exactly uniform on

$$
 \{(P_1,P_2)\in\mathcal A_1\times\mathcal A_2:
                                             \ell^2\nmid D\}.
$$

Holding $P_1$ while repeatedly drawing $P_2$ would generally give
a different law. The construction does not do that.
Every returned pair has $D=\ell\delta$ with $\delta$ positive,
odd and coprime to $\ell$, as required for the square targets.

## 4. Exact sampling and its charged cost

The geometric region for either point, including its parity and
root congruence but before smoothness and roughness tests, is an
affine integer lattice in a rational polygon. Substitute the two
parity conditions and $a\equiv sb\pmod\ell$ into integer
coordinates. The existing exact polygon/floor-sum counter acquires
its cardinality and un-ranks a uniform point in polynomial binary
work; see [composite-ideal point conditioning](composite-ideal-conditioned-atoms.md).
The number of geometric candidates is at most $CV^2/\ell$ at
the retained scales. The preceding eligible-set lower bound shows
that exact rejection sampling accepts each point with probability
at least $c\rho/\log B$.

Every test uses the original paid rational predicates. Accepted
numerators retain verified factorizations. If $\mathcal C_{\rm rat}$
bounds the expected work of one geometric draw and its exact
rational tests, including rejected draws, then one pair trial costs
at most

$$
                  C\frac{\log B}{\rho}\mathcal C_{\rm rat}.
$$

The determinant gate multiplies this by at most two eventually.
In particular no factor $\rho^{-2}$ is incurred: each eligible
point is acquired by its own rejection sampler before the pair
test. The two acquisition costs add. This does not make
$\mathcal C_{\rm rat}$ or $\rho^{-1}$ free or polynomial.
The old verified rational factorization and roughness procedures
may be used unchanged. The determinant and its division by $\ell$
are exact integer arithmetic; $\delta$ is not factored.

One explicit implementation uses the established complete recursive
factorer for the rational predicates. Their operands are below $MV$,
with $\log(MV)=O(\log N/d)$, so it gives

$$
 \mathcal C_{\rm rat}
  =\exp\!\left(O\!\left((\log N/d)^{1/3}
                              (\log\log N)^{2/3}\right)\right)
  =\exp(o(\Lambda_b)).
$$

Exact division and primality checks retain the verified factor lists.
This is a smaller-input call to the proved algorithm, not a
polynomial-time factoring assumption.

A finite implementation need not recognize the good environment.
Use the known lower comparison $\rho_{\min}=2^{-dm_b}$ and cap
each point search at, for example,
$\lceil n^2\log B/\rho_{\min}\rceil$ attempts, with an integer
upper estimate for $\log B$. On the good event, its timeout
probability is at most $\exp(-c n^2)$ eventually. Cap the number
of complete pair trials at $n^2$ as well. A timeout reports failure;
it never makes an incorrect claim about a point. Any backup chosen
by the caller is charged separately from this capped component.
For each fixed public environment and parent,
conditional on returning a pair, these fixed caps preserve the exact
uniform law just displayed. They do not assert uniformity of the
environments selected by successful completion. Every failed
attempt and environment refresh is charged. The caps add only
polynomial factors to the retained rational exponential scale.
These are caps on proposal counts, with each predicate evaluated
exactly to completion. Stopping a value-dependent Las Vegas test at
a wall-clock or work deadline would require a separate error and
law analysis; exact uniformity is not claimed for that variant.
The usual finite backup handles the fixed initial parameter range; no
unknown analytic threshold or good-event oracle is an input.

With those exact predicates and proposal caps, the complete pair
component has uniform conditional mean work
$\exp((1+o(1))\Lambda_b)$, even on an environment where it reports
failure. This includes every rejected rational test. On the enlarged
good event its successful-completion probability tends to one.
This is a component bound, not a replacement for the complete
factoring recursion or a polynomial bound in $\log N$.

All construction and selection are public. Conditional private
square-root fibers remain exact. After acquiring this pair, keep it
fixed through the target and coefficient restarts in the
[parent-root source](planted-parent-root-gate.md) and
[ideal-square construction](planted-square-cofactor-ideals.md).
This proves compatible pair acquisition for that square-target
branch, while the earlier smooth-determinant source retains its
separate joint-count obligation. It does not transfer the old
common-field pool law to the new planted field, acquire many rows
in one field, or establish a smaller complete factoring bound.
