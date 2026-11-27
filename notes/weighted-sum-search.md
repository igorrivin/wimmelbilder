# Shared weighted sums and an adaptive prime-sum search

The classical weighted-sum method gives a proved general factoring bound
of numerical scale $\widetilde O(N^{1/5})$. A simpler prime-sum branch can
finish earlier when the two factors are close. Its progress can be checked
without knowing the gap, and its base-acquisition cost has an exact
finite counting law.

For a distinct odd semiprime $N=pq$, $p<q$, the resulting theoretical
hybrid has expected bit cost

\[
 \widetilde O\!\left(
   \min\left\{N^{1/5},\;1+\frac{q-p}{N^{1/4}}\right\}\right).       \tag{1}
\]

Here $\widetilde O$ suppresses polynomial factors in $\log N$. The bound
is valid for unbalanced factors as well: the fifth-root fallback controls
that case. The algorithm receives only $N$. No factor, gap bound, local
order, or order oracle is an input. This is an instance-sensitive use of
known factoring methods, not a new general factoring exponent or a
polynomial-time claim in the input bit length.

The weighted architecture and its deterministic fifth-root bound are
from [Harvey, Sections 3–4](https://arxiv.org/html/2010.05450v1).
That paper also describes the older prime-sum identity used below.
The later [Harvey–Hittmeir refinement](https://arxiv.org/html/2105.11105v1)
improves logarithmic factors using arithmetic progressions and short
lattice vectors. The explicit raw-source law and the hybrid's accounting
are derived here. The public implementation of the short-window branch
must be distinguished from invoking a complete fifth-root fallback in
the theorem; no unimplemented fallback is assigned to a capped window
routine.

## 1. What the weighted search already guarantees

For positive weights $a,b$, let $S_{a,b}=aq+bp$. Then

\[
 aN+b-S_{a,b}=(p-1)(aq-b),\qquad
 \alpha^{aN+b}\equiv\alpha^{S_{a,b}}\pmod p               \tag{2}
\]

for every unit $\alpha\bmod N$. A candidate $S$ is checkable: test whether
$S^2-4abN$ is a nonnegative square, recover the two integer roots of
$X^2-SX+abN$, try both assignments to $aq,bp$, and check the recovered
factors directly.

Choose a positive integer $r$ with $p\ge\sqrt{N/r}$. Rational
approximation gives some positive weights with $ab\le r$ and

\[
 0\le S_{a,b}-2\sqrt{abN}
       <\frac{\sqrt N}{4r\sqrt{ab}}.                       \tag{3}
\]

For completeness, apply the circle-gap argument to
$\xi=p/q$ and $n=\lfloor\sqrt{qr/p}\rfloor$. It produces
$1\le b\le n$ and an integer $a$ with
$|b\xi-a|\le1/(n+1)$. The size hypothesis makes $a>0$;
$ab<r+1$ gives $ab\le r$. Also
$|aq-bp|<\sqrt{N/r}$. Finally,

\[
 S_{a,b}-2\sqrt{abN}
  =\frac{(aq-bp)^2}{S_{a,b}+2\sqrt{abN}}
\]

implies (3). This is complete coverage, not a random-weight heuristic.

With $m$ common baby powers $\alpha^i$, $0\le i<m$, use the integer
origin and giant count

\[
 L_{a,b}=1+\operatorname{isqrt}(4abN-1),\qquad
 J_{a,b}=1+\operatorname{isqrt}
 \left(\left\lfloor\frac{N-1}{16r^2m^2ab}\right\rfloor\right).
                                                               \tag{4}
\]

The giants are
$\alpha^{aN+b-L_{a,b}}(\alpha^{-m})^j$ for $0\le j<J_{a,b}$.
Equations (2)–(3) guarantee a collision modulo a factor between these
two lists. With $H_r=\sum_{j=1}^r1/j$, the number of giant records is at
most

\[
 H_r\left(r+\frac{\sqrt N}{2m\sqrt r}\right).               \tag{5}
\]

The same baby table serves every weight pair. After ensuring local baby
uniqueness, every globally matched record receives its own quadratic
test; equal residues with different weight/index metadata cannot be
discarded before those tests. The remaining giants have no global baby
matches. A product polynomial evaluated at the babies detects a local
collision, and a whole-$N$ product gcd is refined to a proper nonzero
difference. Fast polynomial arithmetic makes this readout quasi-linear
in the explicit list sizes, up to bit and logarithmic factors.

Taking $r,m$ at the fifth-root scale balances (5) with the baby and row
costs. A batched small-divisor search establishes the size hypothesis
when it is not promised. This is the existing general fifth-root route.
An earlier sixth-root **recognition** route only strips primes through
$N^{1/3}$ and can leave a large semiprime unfactored; it is not a
sixth-root extraction algorithm that can replace this fallback.

## 2. An exact public guard for fresh bases

Fix $m\ge1$ before the current fresh draw. Draw $\alpha$ uniformly from
$\{0,\ldots,N-1\}$.

1. Compute $\gcd(\alpha,N)$. Return a proper factor if found; reject
   $\alpha=0$.
2. For $i=1,\ldots,m-1$, compute the successive powers $\alpha^i$ and
   stop at the first gcd $\gcd(\alpha^i-1,N)$ greater than one. Return a
   proper gcd; reject the source if that first gcd equals $N$.
3. If the scan completes, retain $\alpha$. Its order at each prime is
   at least $m$, so the baby powers are distinct modulo each prime and
   modulo $N$.

Every returned factor is checked by division. A rejected source is not
a completed unsuccessful window search. Fresh trials repeat the guard
until it returns a factor or a suitable base. Operational limits may
interrupt this process, but such an interruption does not certify that
the window has been exhausted.

Put $g=\gcd(p-1,q-1)$ and

\[
 C_m(g)=\sum_{\substack{d\mid g\\1\le d<m}}\varphi(d)^2.    \tag{6}
\]

The exact probability that one raw proposal is rejected is

\[
                         R_m=\frac{1+C_m(g)}N.             \tag{7}
\]

To prove this, a nonzero nonunit source has a proper gcd immediately.
For a unit, let its two local orders be $d_p,d_q$. If their minimum is
below $m$ and they differ, the first nonunit gcd is proper. If they are
equal to $d<m$, the first nonunit gcd is $N$. Thus the rejected unit
sources are precisely the equal-order pairs in (6). A cyclic group has
$\varphi(d)$ elements of order $d$ whenever $d$ divides its order, so CRT
gives $\varphi(d)^2$ such sources. The extra one in (7) is the raw zero.
No independence between different tested exponents is asserted.

Conditioned on a unit input, rejection has probability
$C_m(g)/\varphi(N)$. For distinct odd primes,
$\varphi(N)\ge8N/15$. The raw formula (7) is sharper for our purpose:

\[
 R_m\le\frac1N+
       \frac{(m-1)m(2m-1)}{6N}
       <\frac1N+\frac{m^3}{3N}.                            \tag{8}
\]

In particular, let $N\ge32$ and $M=\lfloor N^{1/5}\rfloor$. For every
$1\le m\le M$,

\[
 R_m<\frac1{32}+\frac1{3\cdot32^{2/5}}
       =\frac{11}{96}<\frac18.                            \tag{9}
\]

Hence fewer than $8/7$ raw proposals are needed in expectation for a
factor-or-certified-base outcome. One proposal uses $O(m)$ modular
multiplications and gcds, with polynomial bit cost per operation.
Small inputs below 32 can be handled directly. The formula is an analysis
using the unknown factors; the guard itself never computes (6).

This acquisition improvement has a limited role. It removes an assumed
or costly large-order base from the randomized short-window routine.
It does not remove the numerical size of the baby or giant tables.

## 3. A complete finite window needs only global matches

For the special weights $a=b=1$, write $S=p+q$. There is the stronger
identity

\[
                 N+1-S=(p-1)(q-1),\qquad
                 \alpha^{N+1}=\alpha^S\pmod N.            \tag{10}
\]

Set

\[
 L=1+\operatorname{isqrt}(4N-1)=\lceil2\sqrt N\rceil,
 \quad m=\lceil\sqrt W\rceil,
 \quad J=\lceil W/m\rceil                                  \tag{11}
\]

for a public positive window length $W$. Obtain a base by Section 2,
then form

\[
 \beta_i=\alpha^i\quad(0\le i<m),\qquad
 v_j=\alpha^{N+1-L}(\alpha^{-m})^j\quad(0\le j<J).          \tag{12}
\]

Sort the baby residues with their indices and test every giant for a
global match. For a match at $(i,j)$, put $t=i+jm$ and ignore it if
$t\ge W$. Otherwise test $S'=L+t$ by the discriminant
$S'^2-4N$, integral parity of the two roots, and their checked product.
Every matched giant's metadata is retained until its own candidate has
been tested. A failed candidate is not a reason to abandon the remaining
matches.

If $0\le S-L<W$, write $S-L=i+jm$ with the ranges in (12). Equation
(10) supplies the exact global match, and the checked quadratic test
returns the factors. A completed no-factor result therefore certifies
that the prime sum is outside this finite window, on the semiprime
promise. No gcd of a large product and no fast polynomial backend is
needed for this branch.

There are $O(1+\sqrt W)$ baby/giant records. The power starting the
giants has an $O(\log N)$-bit exponent; successive giants multiply by a
single precomputed unit stride. Sorting, the guard, gcds, inverses, and
all candidate checks give expected cost

\[
                         \widetilde O(1+\sqrt W),          \tag{13}
\]

provided the bound on $m$ in Section 2 holds. The stored list dimension
is also $O(1+\sqrt W)$. This is an algorithmic bound with explicit
finite lists, not a compact representation treated as free evaluation.
For $W=1$, $m=1$: there is one baby, the order scan is empty, and
the same formulas apply.

If a public gap upper bound $D$ happens to be available, the exact
guaranteed window is

\[
 L\le S\le U_D=\operatorname{isqrt}(4N+D^2),
 \qquad W_D=\max\{0,U_D-L+1\}.                            \tag{14}
\]

The adaptive version below does not require such a bound as input.

## 4. Adaptive windows and the fifth-root fallback

For $N\ge32$, let $M=\lfloor N^{1/5}\rfloor$ and $C=M^2$. Test the
window lengths

\[
                         1,2,4,\ldots,C,                  \tag{15}
\]

where the last update replaces $2W$ by $\min(2W,C)$, and $C$ is tested
exactly once. Each stage obtains its base from fresh raw proposals.
Stop on a checked factor. If the final stage completes without one,
invoke a complete known fifth-root factor algorithm.

The current [public prototype](../code/weighted_sum_search.py) exposes
`order_guard`, `sum_interval_attempt`, and `search_sums`. It uses fresh
raw bases at successive attempts and retains checked factor exits. It
implements the bounded global prime-sum branch, not the fifth-root
fallback. Seeded runs are reproducible controls; the probability theorem
assumes independent uniform raw draws. Its table and draw caps remain
separate from mathematical window exhaustion.

The fallback is part of the mathematical hybrid theorem. A prototype
that exposes only the window stages and stops at its table cap must
return a bounded no-factor or resource outcome there; it has not thereby
implemented the full hybrid. In particular, a bounded failed window is
not a primality certificate.

Let

\[
                         Y=p+q-L\ge0.
\]

If $Y<C$, the first window containing the sum has length at most
$2(Y+1)$. The sum of the square roots of all preceding doubled lengths
is bounded by a constant times $\sqrt{Y+1}$. Equations (9) and (13),
applied conditionally on all earlier history, give expected work
$\widetilde O(\sqrt{Y+1})$. No independence between the success events
of distinct windows is needed: a window containing the sum succeeds
whenever its guard returns a base, and an earlier guard may itself
return a factor.

If $Y\ge C$, all window work is $\widetilde O(M)$, followed by the
known $\widetilde O(N^{1/5})$ fallback. Finally, for $D=q-p$,

\[
 0\le Y\le p+q-2\sqrt N
      =\frac{D^2}{p+q+2\sqrt N}
      \le\frac{D^2}{4\sqrt N}.                            \tag{16}
\]

When $Y<C$, this bounds $\sqrt{Y+1}$ by
$1+D/(2N^{1/4})$. When $Y\ge C$, (16) implies
$D/N^{1/4}\ge2M$, and $M$ differs from $N^{1/5}$ by at most one.
Both cases prove (1). No balance condition on $p,q$ was used.

For example, on the previously studied moderate-gap promise
$q-p\le p^{7/9}$, we have $D\le N^{7/18}$, so (1) yields
$\widetilde O(N^{5/36})$. The adaptive routine need not know that
promise. This is a promised-family consequence of the classical
prime-sum branch; $N^{5/36}$ is still exponential in $\log N$, and the
general worst-case exponent remains $1/5$.

## 5. What would improve the general weighted route

The shared weighted catalogue has three principal numerical dimensions:
the baby count $m$, the weight-row count of order $r$ up to logarithms,
and the giant count of order $\sqrt N/(m\sqrt r)$. Balancing these
displayed costs gives the fifth-root choice. Merely changing those two
parameters does not improve this accounting.

This is not a lower bound for other methods. For instance, an implicit
rectangular geometric catalogue can admit product/multipoint compression
when its exponent is affine in the rectangle indices. The weighted
origins $\lceil2\sqrt{abN}\rceil$ are not affine. A proposed tangent
replacement must charge both the number of ratio blocks and the enlarged
offset windows needed to cover its curvature error. A successful new
contraction would also have to preserve the global-match candidate tests
and proper-factor refinement. No improved general complexity for that
replacement is established here.

## 6. Lean scope and numerical controls

The [bit-scale analysis](gap-bit-complexity.md) distinguishes the size of
the gap from uncertainty in the sum, and gives the resulting exponents
at 2048 and 4096 bits. Its integer inequality is checked separately in
`GapCost.lean`.

[WeightedSumCertificate](../formalization/Wimmelbilder/WeightedSumCertificate.lean)
checks the discriminant identity, recovery of the two weighted integer
roots, and the local monoid exponent reduction.
[WeightedSumSearch](../formalization/Wimmelbilder/WeightedSumSearch.lean)
checks the sum-exponent relation from a supplied annihilator, the first
simultaneous divisibility implication, and the exact quotient/remainder
interval partition. The CRT order counts, expected costs and Python
implementation are ordinary arguments and computations, not machine-cost
theorems in Lean.

The [saved finite checks](../code/results/weighted-sum-checks.json) cover
40,260 raw guard cases and 280 complete rejection laws, 16,104 searches
whose intervals contain the true sum, 112 fixed-seed doubling runs, and
257 interval partitions. Named regressions include a false global match
before the true sum, an otherwise matching candidate in the padded tail,
equal and unequal short local orders, and the separate table, draw and
window exits. Four malformed inputs are rejected. These checks support
the implementation; the stated general bounds follow from the proofs.

The new [close-prime fixtures](../code/fixtures/weighted-close-inputs.json)
were constructed before invoking the public search. Starting with the
first certified prime $p$ from each earlier model and its certified
prime divisor $F\mid p-1$, the
[generator](../code/build_weighted_close_fixtures.py) scans
$q=p+2kF$, $1\le k\le10000$. A probable-prime screen is used only to
avoid unnecessary construction work. Final primality follows from
explicit Proth/Pocklington certificates, verified separately with ordinary
Python integers. All 174 visited candidates are retained, including the
rejected screens. The selected indices are $k=33$ and $141$.

For both fixtures, the public call is `search_sums(N, 2**20, seed=seed)`;
no factor, gap or sum offset is passed. Seeds are fixed to 20261127 and
20261128. Every run is retained in
[weighted-sum-close-large.json](../code/results/weighted-sum-close-large.json).

| Actual input bits | Diagnostic sum offset $Y$ | First covering width | Final baby size | Completed outcomes |
|---|---:|---:|---:|---|
| 2048 | 1,302 | 2,048 | 46 | Both seeds return checked factors |
| 4096 | 22,501 | 32,768 | 182 | Both seeds return checked factors |

Each 2048-bit run uses 12 raw bases, 155 baby records accumulated over
the stages, 136 visited giants and 24 modular-power calls. Each 4096-bit
run uses 16 raw bases, 620 accumulated baby records, 559 visited giants
and 32 modular-power calls. Each has one successful discriminant check.
The search arithmetic uses Python integers and sorted lists. The saved
wall times measure these runs, not a complexity exponent or a general
success frequency. Fixture certification is separate from the search.

For comparison with the unchanged earlier inputs,
[weighted-sum-original-large.json](../code/results/weighted-sum-original-large.json)
records one declared seed per size with maximum width 4,096. Both
complete the window without a factor. Their true offsets have 340 and
681 bits, respectively; the finite completed window is far shorter.
These misses neither refute the randomized method nor imply that a
reasonable number of repetitions reaches the missing sums. All numerical
outcomes, including these unsuccessful runs, remain outside the
theoretical manuscript.

The constructed close-prime inputs illustrate the explicit gap condition.
They do not establish that arbitrary semiprimes satisfy it. The current
prototype has no fifth-root fallback: `window_exhausted` and
`resource_limit` retain their stated finite scopes.
