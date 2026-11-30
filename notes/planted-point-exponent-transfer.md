# A uniform smaller-input bound for one planted field value

Let $A$ be any correct complete integer factorer, and let
$\overline T_A(m)$ bound its expected work uniformly over integers
of at most $m$ bits. There is an actual source-or-factor operation
with complete expected work

$$
 \mathbb E W_{\rm point}(N)
 \le P(n)\bigl(1+\overline T_A(s(n))\bigr),\qquad
 s(n)=8192\left\lceil\sqrt{n m_b}\right\rceil,
$$

where $n=\mathrm{bitlength}(N)$, $m_b=\mathrm{bitlength}(n)$,
and $P$ is a fixed polynomial. The schedule and $P$ do not depend
on an assumed factorer exponent. The operation returns either a
proper factor of the odd composite $N$, or an eligible rational
point, its complete rational factor records, and a newly sampled
field form with one planted, fully factored smooth value. Its
fixed-point coefficient law is exactly the original raw source
conditioned on the stated central value event.

Consequently, for every fixed $\alpha>0$, an auxiliary bound
$\overline T_A(m)\le\exp(m^{\alpha+o(1)})$ gives the component bound

$$
                 \mathbb E W_{\rm point}(N)
                    \le\exp(n^{\alpha/2+o(1)}).
$$

The current complete one-third-scale factorer thus gives a
one-point acquisition bound $\exp(n^{1/6+o(1)})$. This is not a new
complete factoring bound. Each invocation samples its field after
choosing the point. It does not acquire more relations in that same
field, a shared field pool, or a useful seed relation. Section 6
identifies the actual costs which prevent that substitution.

## 1. A fixed executable endpoint schedule

Set

$$
 \kappa=4504,\qquad b_0=100,\qquad q_*=4097,\qquad
 K_0=4\kappa b_0=1801600.
$$

Take $d\ge3$ to be the least odd integer satisfying
$K_0d^2m_b\ge n$. Define

$$
 e_B=100dm_b,\qquad B=2^{e_B},\qquad
 e_0=\left\lfloor\frac{n-5}{2\kappa d}\right\rfloor-1,
 \qquad
 e_1=\max\left\{e_B,
          \left\lceil\frac{e_0+2dm_b}{4097}\right\rceil\right\},
$$

$$
 Y_0=2^{e_0},\quad y=2^{e_1},\quad V=Y_0^6,\quad
 M=\lfloor N^{1/d}\rfloor,\quad E=2^{d^2m_b},
$$

$$
 W=M^2V^2E^4,\qquad H=2^{d+20}d^{10}WE^4.
$$

First compute $n,m_b,d,e_B,e_0$ and test $e_0>e_B$, before
forming $Y_0=2^{e_0}$ or any later powers. A failed test uses the
finite fallback in Section 3; in particular a negative $e_0$
is never used as an integer-power exponent. All remaining
quantities are obtained by integer arithmetic. Test
$e_1=e_B$, $s(n)<n$, the geometric and coefficient
guards used below, and the explicit raw-value guard

$$
                1471(12d^2m_b+6de_0)\le n-1.
$$

The tested guards eventually hold. Indeed,

$$
 d\sim\sqrt{\frac{n}{K_0m_b}},\qquad
 \frac{e_0}{e_B}\longrightarrow2,\qquad y=B,
$$

$$
 \log_2M=O(\sqrt{nm_b}),\qquad
 \log_2H=\left(\frac8{K_0}+o(1)\right)n.
$$

In particular $V/M\to0$, $8MH<N$, and $2H+1<N$ eventually.
The source coefficient envelope
$\log_2(32(d+2)(2H+1)M)\le12d^2m_b$ holds because its
leading coefficient is $8$, while
$\log_2M,e_0=o(d^2m_b)$. Its corresponding raw-value guard
has the exact limiting margin

$$
 \frac{12}{K_0}+\frac3\kappa
       =\frac{303}{450400}<\frac1{1471},
       \qquad303\cdot1471=445713<450400.
$$

The theorem's prescribed rational parent is a known prime
$p\in(Y_0,2Y_0]$. A gcd with $N$ either verifies $p\nmid N$
or returns a proper factor. Alternatively acquire $p$ by uniform
interval proposals and exact primality tests, with at most $n^3$
proposals per attempt. The same fixed-ratio prime count used in
source Appendix F.5 gives polynomial work and success $1-o(1)$.
No smaller internal parent label is required for this top-value
operation: its algebraic multiplier is $1$. An internal multiplier
$B<\ell\le Y_0$ and its root lattice would be a separate supplied
input, not an output silently furnished by this theorem.

The primary source is the November 26, 2026
[multilevel manuscript](https://crypto.sjtu.edu.cn/factoring.pdf),
SHA-256
2b534eaf77fb2b9712018879059d8d4667c40c0a4adf2fff90efc22fb356cfc9.
We use Appendix A.2 for the actual forms, Proposition B.1 and
Corollary B.2 for rational points, the direct interval comparison
(B.26), and the explicit coefficient/value inequalities in
Appendix F.2. The proof below rechecks their ranges at this degree;
it does not assume the old degree rule.

## 2. Actual rational point acquisition

Draw the source environment $g=(r,Q)$: a uniform prime
$Q\in(3M/4,M]$ and an independent uniform integer
$r\in(M/2,3M/4]$. Use at most $n^3$ proposals for $Q$.
Conditional on obtaining a prime its law is exactly uniform in
that prime interval. A nonunit $Q$ gives a proper gcd factor,
since $0<Q<N$. Set $G(X,Y)=QX-rY$.

For this fixed $g,p$, propose geometric points satisfying

$$
 \frac V2<b\le\frac{3V}4,\qquad
 \frac{MV}{16}\le rb-Qa\le\frac{MV}{8},\qquad
 a\equiv rQ^{-1}b\pmod p.
$$

The parent congruence is built into the proposal. Testing it
after uniform unrestricted proposals would introduce an
unpaid factor $p$. To implement the stated proposal, draw $b$
uniformly in its integer interval; intersect its allowable
$a$ interval with the displayed progression modulo $p$.
The real interval length is independent of $b$. Use a common
padded number of progression positions for every $b$ and reject
positions outside the interval. Each retained geometric pair has
the same raw mass. The padding costs a bounded factor because
$V/p\to\infty$. This uses polynomial integer work; exact floor-sum
counting in the
[divisor-block construction](divisor-block-modular-kernel.md)
is another available implementation.

Reject $p\mid b$. Compute the positive integer
$c=(rb-Qa)/p$, and run $A$ to completion on $c$ and $b$.
Keep their complete verified prime lists. Accept exactly when
$c$ is $B$-smooth and $b$ is $B$-rough. Together with $p\nmid b$
these conditions imply $\gcd(a,b)=1$; the geometry gives
$0<a<b$ and $12a\le11b$. Every call, including calls on rejected
points, is charged. No prime list through $B$ is constructed.

Both operands have at most $s(n)$ bits. For all sufficiently
large guarded inputs,

$$
 \mathrm{bitlength}(c),\mathrm{bitlength}(b)
 \le2+\frac nd+6e_0
 \le2+\left(1+\frac3\kappa\right)\sqrt{K_0nm_b}
 \le8192\left\lceil\sqrt{nm_b}\right\rceil.
$$

The rational smoothness parameter is bounded, rather than growing
with $d$:

$$
 \frac{\log(MV/p)}{\log B}\longrightarrow
             \frac{K_0}{b_0}+10=18026.
$$

The direct interval theorem used in (B.26) permits
$1\le u\le\exp(\sqrt{\log B})$, with relative error
$O(\log(u+1)/\log B)$. Its global comparison and positivity
of Dickman's function on this fixed compact range give a fixed
$c_\rho>0$ with $\rho_p\ge c_\rho$, uniformly in the top labels.
This is an asymptotic existence of a fixed constant, not a
practical estimate of its size.

All geometric and sieve errors in Proposition B.1 vanish. In
particular,

$$
 \frac{Y_0B^3\log B}{V}
           =\frac{B^3\log B}{Y_0^5}\longrightarrow0.
$$

The proof supplies a common environment event $\mathcal G$,
valid simultaneously for the top labels, with probability $1-o(1)$.
Its exceptional bound is at most a fixed multiple of

$$
 \frac{\log M\log B}{\rho_p}
       \left(\frac{Y_0^2}{V^2}+\frac{Y_0}{M}\right)=o(1).
$$

The negative exponential scale is $\sqrt{nm_b}$, while
$1/\rho_p$ is fixed. On $\mathcal G$, the actual rational
acceptance probability is at least $c/\log B$ for a fixed $c>0$.
The common event is an analytic guarantee, not an executable
membership test.

No $B$-roughness preprocessing of $N$ is used here. In the
proof of B.1 the smooth numerator and rough denominator need
to be units modulo $Q$ and the parent prime, not modulo $N$.
Here $Q,p>B$, $b<Q$, and $p\nmid b$ supply the needed conditions.
The source's fixed-$N$ exclusions of prime labels are handled by
the displayed gcd exits.

After the first rationally eligible point, compute
$g_0=\gcd(rb-Qa,N)$. Since $0<rb-Qa<MV<N$, $g_0>1$ is a
proper factor. If $g_0=1$, then $G(P)$ is a unit modulo $N$.
Moreover the primitive point and the source identity at
$(r,Q)$ give the required $\gcd(\widehat F(P),G(P))=1$:
for a prime dividing $G(P)$, both $b$ and $Q$ are units and
$\widehat F(P)\equiv(b/Q)^dN$ modulo that prime.
Thus the next coefficient sampler's input conditions are
actually established, not assumed at unpriced probability.

## 3. Finite attempts and exact conditional laws

Use at most $n^3$ geometric proposals in each rational attempt.
On a fixed good environment the probability of exhausting them is
at most $\exp(-cn^3/\log B)=o(1)$. If the cap expires, discard
the environment and begin a fresh attempt. Each complete
factorer call is allowed to finish; no value-dependent
wall-clock timeout is imposed.

At fixed $g,p$, conditional on completing the rational phase,
the point is exactly uniform on its eligible set. A cap on the
number of equal-mass proposals preserves this law. Conditional
further on returning a nonfactor record, it is uniform on the
subset where $G(P)$ is a unit modulo $N$. Canonical factor lists
make these predicates independent of the factorer's random tape.
The environment returned with a record is completion-weighted
and unit-mass-weighted; it is not asserted to be uniform on
$\mathcal G$ or to have the original environment law.

Prime failures and bad environments are charged. Since
$\Pr(\mathcal G)=1-o(1)$, a complete attempt reaches a proper
factor or a valid coefficient-sampling input with probability
bounded below by a positive constant for all sufficiently large
$N$. No lower bound on the fraction of unit-$G$ eligible points
is needed: the complementary points produce factors.

All guards are explicit integer tests. Their failures occur only
at finitely many input sizes, by Section 1. On a failed guard
use trial division to factor the input. For guarded attempts
that exhaust a finite proposal cap, a persistent trial-division
counter may advance by one trial before the next attempt.
This ensures eventual fallback on any finitely many exceptional
sizes without supplying an analytic threshold. It adds polynomial
work per large-input attempt. Trial division over an
input-dependent growing interval is not charged as polynomial;
only a fixed finite exceptional range is absorbed into $P$.

Uniform integer draws use exact fair-bit rejection with their
complete means paid. The field sampler below has finite
expected work and almost-sure termination. No assertion of
termination on every infinite random tape is needed.

## 4. The planted field and factor records

Use Appendix A.2's explicit digit construction to acquire
$\widehat F,F_0$ satisfying

$$
 \widehat F(r,Q)=N,\qquad
 \|\widehat F\|_\infty\le d2^dM,\qquad
 F_0\equiv h_d\pmod2,
$$

where $h_d$ is the prescribed irreducible degree-$d$ binary
form over $\mathbb F_2$. Apply the exact
[one-point sampler](planted-smooth-value-field-source.md)
at the retained point $P$, with these $W,H$, top multiplier $1$,
and cutoff $y=B$. The actual output is

$$
 F=F_0+2w\widehat F+2GR_c,\qquad
                     F(P)=v_{\rm alg}\in\mathcal S_B,
$$

where $\mathcal S_B$ is the central odd smooth shell of that
sampler. Keep $P$ fixed during coefficient restarts.

The finite guards $W\ge2|G(P)|$, $H\ge44(b+1)$,
$\lceil(2H+1)/b\rceil\ge2(d-1)$ and the two central-height
bounds follow from the explicit windows, just as in that note.
They can also be tested before invoking the sampler.
The shell has $O(n)$-bit endpoints. Its two integer sampling
guards, $k_X^4\le B$ and
$B^{\mathrm{bitlength}(k_X)}\le X$, hold eventually:
$\log X=\Theta(n)$, $\log B=\Theta(\sqrt{nm_b})$,
and its algebraic smoothness parameter is comparable to $d$.
More precisely its leading ratio is
$u_{\rm alg}/d\to 8/b_0+3K_0/(\kappa b_0)=12.08$.
The exact factored-shell sampler therefore has polynomial mean
work in the expanded input and does not enumerate a base.

Every accepted original coefficient tuple has the same path
mass. The returned raw form is exactly
$\nu_g\mid\{F(P)\in\mathcal S_B\}$ for this fixed $g,P$.
Its value has the coefficient-fiber weighting of that law,
not a uniform shell marginal. One coefficient trial has the
degree-independent lower bound
$p_0=\tfrac14\,132^{-48}$; all failed shell and coefficient
trials are included in the complete mean.

The record includes the complete factorizations of
$-G(P)=pc$, the denominator $b$, and $v_{\rm alg}$.
The factorer is not called on $v_{\rm alg}$ or on $N$.
The primitive part of $F$ is irreducible over $\mathbb Q$
by reduction modulo two, and $F(r,Q)=N(1+2w)$.
Content can be acquired by coefficient gcds; its divisibility
in the already factored value permits exact value-factor
adjustment. No leading-coefficient or discriminant factorization
is hidden in this output.

This is the raw conditioned field record. Further ideal-admission
or initialization checks would create a further conditioned law
and require a paid success estimate. The theorem does not return
an initialized factor-base pool.

All point, factorization and coefficient decisions depend only
on public data and fresh public randomness. Conditional on any
previous public history, changing a saved root to another root
of the same supplied square image leaves every decision and
output probability unchanged. Thus any supplied complete
conditional private-root fibers are preserved. No new independent
seed directions are manufactured by the point or field choices.

## 5. Complete uniform work

Immediately before a call to $A$ its operand is fixed by the
public history and has at most $s(n)$ bits. Its conditional
mean is therefore at most $\overline T_A(s(n))$. There are at
most $2n^3$ such calls per rational attempt, regardless of
whether its environment is good. Exact primality tests,
geometric sampling, gcds, construction and checking of the
forms, and the planted shell/coefficient sampler have
polynomial complete mean work in $n$.

Summing mean costs over the events that successive whole
attempts are reached gives

$$
 \mathbb E W_{\rm point}(N)
       \le P(n)\bigl(1+\overline T_A(s(n))\bigr).
$$

This uses the uniform positive attempt-success bound, not
independence between an attempt's duration and its outcome.
It includes unsuccessful environments, prime proposals,
factorer calls, coefficient trials, and the finite fallback.
The polynomial is fixed by this one executable schedule.

Since $s(n)=n^{1/2+o(1)}$, the fixed-$\alpha$ consequence is
$\exp(n^{\alpha/2+o(1)})$. The functional inequality, rather
than this consequence alone, is the useful statement for any
future uniform bootstrap. No noncomputable real parameter or
$\alpha$-dependent asymptotic threshold is an algorithmic input.

## 6. What still prevents a complete exponent transfer

The existing recursive factoring epoch has the complete call
inequality

$$
 \overline T_{\mathcal B(A)}(n)
 \le\exp(n^{1/3+o(1)})
       \left(1+\overline T_A(n/2+O(1))
                    +\overline T_A(n/1471+O(1))\right).
$$

Its calls and retries are priced in the
[bootstrap ledger](recursive-factorization-bootstrap.md) and
subsequent complete retunings. A single composition with a fixed
auxiliary factorer of exponent $\alpha$ gives
$\max\{\alpha,1/3\}$. This is not a restriction on a new
self-recursive stage: its constant-fraction calls can instead invoke
that new stage on strictly smaller inputs, exactly as in the existing
complete recursion. Their costs then form a recursive sum at the new
scale; they do not have to retain the old exponent. The parent
acquisition and call-count budget of the displayed epoch remains on
the one-third scale.

The new planted operation changes a different part of the
algorithm: it removes algebraic rejection at one point by
resampling field coefficients.

Putting this larger degree into the old complete epoch would
also increase its explicit base and private-shape charges:

$$
 \log B=\Theta(\sqrt{n\log n}),\qquad
 2\kappa d\log d=\Theta(\sqrt{n\log n}).
$$

Those are retained sufficient acquisition budgets, not
running-time lower bounds. They are not supplied or eliminated
by the present one-point theorem. Likewise a further point in
the same fixed field reintroduces the event in
[algebraic-value acquisition](algebraic-value-acquisition-scale.md).
Sampling a new field at every request changes the algebraic
objects whose valuations must cancel. The exact quadratic
pooled reader is not a map from these odd-degree fields.

The remaining constructive task is a shared-model composition
of the acquired records, with useful seed incidence and complete
cost fitting the displayed smaller-input budget. The uniform
record generator is proved here; that composition is not an
assumption of a claimed complete algorithm. No complete
factoring-exponent or log-star improvement is asserted.
