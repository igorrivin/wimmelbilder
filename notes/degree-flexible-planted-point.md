# A degree-flexible source for one factored field value

Let $\overline T_A(s)$ bound the expected work of a correct complete
integer factorer, uniformly over inputs of at most $s$ bits. Fix a
**polynomial-time computable** integer schedule $d=d(n)$ which is odd,
tends to infinity, and satisfies

$$
                 d^2m_b=o(n),\qquad m_b=\mathrm{bitlength}(n).
$$

There is an actual source-or-factor operation, on odd composite $N$ of
bit length $n$, with complete expected work

$$
 \mathbb E W(N)\le P_d(n)
       \left(1+\overline T_A\left(8\left\lfloor n/d\right\rfloor\right)\right)
$$

for all sufficiently large inputs. Here $P_d$ is a fixed polynomial
for the chosen schedule; its constants and the finite exceptional
range may depend on that schedule. The operand constant $8$ is
absolute. The operation returns a proper factor, or one eligible
rational point with its factor records and a newly sampled field form
with one fully factored smooth value. No call to $A$ on $N$ is used
as a fallback.

The field is sampled after the point. This theorem neither adds a
record to a supplied field nor acquires a useful relation among saved
private roots. Its improvement over the
[fixed square-root-degree schedule](planted-point-exponent-transfer.md)
comes from increasing the rational smoothness cutoff. The old complete
factoring epoch and its shared-field rank bound are not inherited.

## 1. An executable schedule and the actual heights

Put $\kappa=4504$. First compute $d,n,m_b$ and

$$
 e_0=\left\lfloor\frac{n-5}{9008d}\right\rfloor-1,
       \qquad e_B=e_0-1.
$$

Test that $d\ge5$ is odd, $d\le n$, $d^2m_b\le n$, and $e_0\ge2$
before forming powers. Failed guards use the independent trial-division
fallback described below. Set

$$
 Y_0=2^{e_0},\quad B=2^{e_B}=Y_0/2,\quad V=Y_0^6,
 \quad M=\lfloor N^{1/d}\rfloor,\quad E=2^{d^2m_b},
$$

$$
 W=M^2V^2E^4,\qquad H=2^{d+20}d^{10}WE^4.
$$

These are finite integers obtained in polynomial bit work. No prime
base through $B$ is enumerated. Test $V<M/4$, $MV<N$, $2H+1<N$, and

$$
                 C_F=32(d+2)(2H+1)M<N.
$$

The explicit coefficient construction below has height at most $C_F$.
This is an actual height test, replacing the old envelope
$12d^2m_b$, which need not bound the coefficients at the new degree.
The relevant estimates are

$$
 e_0=\frac{n}{2\kappa d}+O(1),\qquad
 \log_2H=\left(2+\frac6\kappa\right)\frac nd
                    +8d^2m_b+O(d+\log d)=o(n).
$$

Consequently all these guards eventually hold. In particular the
coordinate box is smaller than $M/4$, and full-$N$ content or leading
coefficient rejection is impossible for a nonzero coefficient of
absolute value less than $N$.

If an internal cutoff name is wanted, the literal old recurrence gives

$$
 \max\left\{e_B,\left\lceil\frac{e_0+2dm_b}{4097}\right\rceil\right\}=e_B
$$

eventually. The construction here needs only the top rational parent
and does not acquire an internal parent or root lattice.

## 2. The rational point, including all rejected work

Acquire a prime $p\in(Y_0,2Y_0]$ and a prime
$Q\in(3M/4,M]$ by uniform integer proposals and exact primality tests,
each with a cap of $n^3$ proposals per whole attempt. A prescribed
verified prime $p$ in this interval is also permitted. Test their
gcds with $N$; nonunit primes give proper factors. Conditional on
passing its primality-proposal cap, and before its gcd test, each
sampled prime is exactly uniform in its interval.
Draw $r$ uniformly in $(M/2,3M/4]$ and put $G=QX-rY$.

Propose points $P=(a,b)$ with

$$
 V/2<b\le3V/4,\qquad MV/16\le rb-Qa\le MV/8,
             \qquad a\equiv rQ^{-1}b\pmod p.
$$

The parent congruence is built into the proposal. For each uniformly
drawn $b$, use a common padded number of positions in the permitted
$a$ progression, rejecting padding. The real interval length does
not depend on $b$, and $V/p\to\infty$; the resulting geometric points
have equal raw mass and padding costs a bounded factor.
Reject $p\mid b$. Factor the two actual integers

$$
                       c=(rb-Qa)/p,\qquad b
$$

using $A$, and accept precisely when $c$ is $B$-smooth and $b$ is
$B$-rough. Every completed factorer call, including rejected points,
is charged. These tests imply primitivity, and the box gives
$0<a<b$ and $12a\le11b$.

There are at most $n^3$ geometric proposals in one whole attempt.
The operands obey the literal bound

$$
 \mathrm{bitlength}(c),\mathrm{bitlength}(b)
 \le3+\left\lfloor n/d\right\rfloor+6e_0
 \le8\left\lfloor n/d\right\rfloor.
$$

Indeed $6e_0\le\lfloor n/d\rfloor$, since $9008de_0\le n$,
and $d\le n$. Thus no rejected point hides a larger oracle operand.

The analytic input is the actual proof of Proposition B.1 and the
direct interval estimate (B.26) in the pinned
[multilevel manuscript](https://crypto.sjtu.edu.cn/factoring.pdf),
SHA-256 2b534eaf77fb2b9712018879059d8d4667c40c0a4adf2fff90efc22fb356cfc9.
Its whole-box rational argument applies at these parameters:

$$
 \frac{\log(MV/p)}{\log B}\longrightarrow2\kappa+5,
 \qquad \frac{Y_0B^3\log B}{V}=O\left(\frac{\log Y_0}{Y_0^2}\right)=o(1).
$$

The bounded smoothness parameter is in B.26's range
$1\le u\le\exp(\sqrt{\log B})$; direct intervals have relative
error $O(\log(u+1)/\log B)$. Hence the rational smooth densities
are bounded below by a positive constant, uniformly in the top
parent. This constant is fixed but need not be practically large.
The common exceptional-environment bound is

$$
 O\left(\frac{\log M\log B}{\rho_*}
              \left(\frac{Y_0^2}{V^2}+\frac{Y_0}{M}\right)\right)=o(1).
$$

On the common good event, the actual geometric acceptance probability
is at least $c_0/\log B$. The $n^3$ proposal cap therefore fails with
probability at most $\exp(-c_0n^3/\log B)=o(1)$.
The good-environment event is not tested by the program.

No $B$-rough preprocessing of $N$ is required. The rational proof
needs units modulo $Q$ and $p$: here $Q,p>B$, $b<Q$, and $p\nmid b$
give them. After eligibility, test $\gcd(rb-Qa,N)$. Because
$0<rb-Qa<MV<N$, a nonunit outcome is a proper factor; otherwise
$G(P)$ is a unit. No lower bound on the fraction of unit-$G$ points
is needed for the source-or-factor success bound.

## 3. Acquiring the public parity polynomial

Do not reuse the old $2^{O(d)}$ exhaustive search. Sample a uniform
monic degree-$d$ polynomial over $\mathbb F_2$ and apply an exact
polynomial-time irreducibility test, repeating until success.
There are at least $2^{d-1}/d$ monic irreducibles for $d\ge3$:
elements in proper subfields of $\mathbb F_{2^d}$ number at most
$\sum_{j=1}^{\lfloor d/2\rfloor}2^j\le2^{d-1}$, and each
full-degree irreducible has $d$ roots. Thus the mean is at most
$2d$ proposals. Repeated squaring modulo the proposed polynomial
and polynomial gcds implement the test in polynomial bit work.

Fix the acquired public irreducible form $h_d$ thereafter. Appendix
A.2's digit and parity constructions give integral forms

$$
 \widehat F(r,Q)=N,\qquad \|\widehat F\|_\infty\le d2^dM,
 \qquad F_0=\widehat F+GR_{c^{(0)}}\equiv h_d\pmod2,
$$

where $c^{(0)}$ is binary. The raw coefficient law, denoted
$\nu_{g,h_d}$, is independent uniform
$w\in(W,2W]$ and $c_j\in[-H,H]$ in

$$
             F=F_0+2w\widehat F+2GR_c.
$$

Its finite parameterization is the same one used by the
[exact planted-value sampler](planted-smooth-value-field-source.md).
The law here is conditioned on the acquired $h_d$ as well as $g$;
no old deterministic choice or enumeration cost is suppressed.

## 4. An adaptive shell with a proved polynomial sampler

Keep the accepted point fixed through all coefficient restarts.
Put $g_P=|G(P)|$, $D=d-1$, and

$$
 X=\left\lfloor Hg_Pb^D/8\right\rfloor,\quad
 k_X=\mathrm{bitlength}(X),\quad h_X=\mathrm{bitlength}(k_X),
$$

$$
 e_y=\min\left\{e_B,\left\lfloor\frac{k_X-1}{h_X}\right\rfloor\right\},
                    \qquad y(P)=2^{e_y}.
$$

Test $X\ge2$, $k_X^4\le y(P)$, and $y(P)^{h_X}\le X$.
The last inequality is already an exact consequence of the definition:
$h_Xe_y\le k_X-1$ and $2^{k_X-1}\le X$.
All these tests eventually pass uniformly over the point box. In fact

$$
 \log_2X=3\log_2M+(6d+12)e_0+8d^2m_b+O(d+\log d)
              =\frac{3n}{\kappa}+O(n/d+d^2m_b),
$$

so $k_X=\Theta(n)$, $h_X=\Theta(\log n)$, and both
$e_B$ and $(k_X-1)/h_X$ grow faster than $\log k_X$.
The [tilted smooth-shell source](tilted-smooth-shell-source.md)
therefore samples odd $y(P)$-smooth integers in $(X,2X]$, with
complete factorizations, in polynomial expected work. Its odd-output
rejection has bounded mean. Since $y(P)\le B$, every such value is
also $B$-smooth. We do not identify this with the entire $B$-smooth
shell when the adaptive cutoff is smaller.

The coefficient sampler's remaining finite guards are checked directly:

$$
 W\ge2g_P,\quad H\ge44(b+1),\quad
 K=\left\lceil(2H+1)/b\right\rceil
          \ge\max\{2D,\ 8\cdot132^{48}\},
$$

$$
 |F_0(P)|+4W|\widehat F(P)|\le Hg_Pb^D/4.
$$

They eventually hold uniformly. The actual point geometry gives
$|\widehat F(P)|/(g_Pb^D)\le12d(d+1)2^d$ and
$|R_{c^{(0)}}(P)|/b^D\le12$; the displayed ratio $H/W$ proves the
central inequality and padding bounds. Neither $M\le E$ nor
$Y_0\le E^{1/(2\kappa)}$ is needed. Primitivity and
$\widehat F(r,Q)=N$ give $\gcd(\widehat F(P),g_P)=1$ after the
unit-$G(P)$ check, exactly as in the original one-point proof.

The literal padded sampler has acceptance at least
$p_0=\tfrac14\,132^{-48}$, uniformly in the degree and value.
It returns exactly

$$
 \nu_{g,h_d}\mid
 \{F(P)\in(X,2X],\ F(P)\text{ odd and }y(P)\text{-smooth}\}.
$$

The returned value has the coefficient-fiber weighting of this law;
it is not asserted to be uniform on the shell after coefficient
acceptance. All output and intermediate bit lengths are polynomial
in $n$.

The primitive part is irreducible by reduction modulo two. Content
is acquired by coefficient gcds and can be removed from the already
factored value. Leading/content gcds with $N$ either are units or give
proper factors, by the height test. The derivative full-$N$ rejection
has conditional probability at most $1/(Kp_0)=o(1)$: successive last
digit indices change the derivative at $r/Q$ by the unit
$-2G(P)$, and $K<N$. Proper derivative gcds are factor exits.
The explicit guard $K\ge8\cdot132^{48}$ makes this rejection
probability at most $1/2$ even at the finitely many smaller guarded
inputs, so derivative restarts always have bounded mean.
Additional gates create the corresponding further conditioned law.
No discriminant factorization or initialized ideal pool is supplied.

If the old raw-value size is desired, the additional executable guard
$(2X)^{1471}<N$ also eventually holds, since
$3/4504<1/1471$. It is not needed to price the factorer: the algebraic
value is generated with its factors, not sent to $A$.

## 5. Whole attempts, fallback and exact laws

Immediately before each oracle call its operand is fixed by the
reached public history. The uniform conditional mean is at most
$\overline T_A(8\lfloor n/d\rfloor)$, with at most $2n^3$ calls
per whole rational attempt. Prime acquisition, the schedule itself,
the public parity polynomial, all arithmetic, and shell/coefficient
restarts have polynomial complete mean work.

Prime or geometric proposal exhaustion discards the environment and
starts a fresh whole attempt. On all sufficiently large inputs,
each reached attempt returns a field record or a factor with a
uniform positive probability. Summing costs over the events that
successive attempts are reached gives the claimed mean bound; no
independence between an attempt's duration and its outcome is used.

An explicit failed parameter guard invokes independent trial division
on $N$. Such failures occur only in a fixed finite range for the chosen
schedule. To cover any remaining finitely many exceptional analytic
sizes, advance one persistent trial divisor **before each fresh whole
attempt**. This eventually finds a factor if all attempts fail. Never
preempt a running factorization or coefficient trial by elapsed time.
For large inputs the added work per reached attempt is polynomial;
the finite exceptional range is absorbed in the schedule-dependent
constant. No input-dependent growing trial-division range is charged
as polynomial uniformly in $n$, and no recursive oracle call on $N$
is used to handle it.

At the end of the rational phase, for fixed $g,p,h_d$, the retained
point is uniform over its eligible
set, and over the unit-$G$ subset conditional on a nonfactor point.
The finite proposal caps and the independent epoch-count backup do
not change that statement. The environment returned with a record
is completion-weighted; it is not uniform on the analytic good set.
For a fixed retained point the raw coefficient law is exactly the
one in Section 4. Further field gates give further conditioning.
All decisions use public data and fresh public randomness, so any
previously supplied complete conditional private-root fibers remain
intact. No independent private direction is created.

## 6. The remaining shared-rank cost

For example, choose the least odd $d\ge m_b$. Then the actual oracle
operands have $O(n/\log n)$ bits, while a supplied reader costing
$\exp(O(d\log d))$ costs $n^{O(\log\log n)}$ on polynomial-size
written data. This is a component tradeoff, not a complete factoring
recurrence.

The retained shared-field guarantee still has a row ceiling of the form

$$
 R_{\rm new}\le(1+\textstyle\sum_jd_j)B+2+
                 \sum_j\bigl(\mathrm{bitlength}(|D_j|)+h_j\bigr),
$$

where $D_j$ is the bad-support integer and $h_j$ bounds the relevant
field squareclass dimension. The cap furnished by this sufficient
guarantee still budgets at least $B=\exp(\Theta(n/d))$ completed
rows, even if the reader never enumerates the prime base. This is a
retained sufficient budget, not a lower bound on actual rank or on
other algorithms. The one-point
construction also samples a new field after choosing each point;
it does not deliver those rows in one fixed field. Neither the old
shared-field law nor its second-moment estimates transfer merely
from this exact one-point conditioning. A proved smaller terminal
support or an acquired useful same-field rank deficit remains needed.

## 7. The finite companion

[FlexiblePointParameters.lean](../formalization/Wimmelbilder/FlexiblePointParameters.lean)
proves three integer statements: the actual adaptive minimum cutoff
has both dyadic upper bounds; integer exponent bounds imply its lower
smoothness guard; and the literal degree-dependent floor gives the
operand expression bounded by $8\lfloor n/d\rfloor$. The first uses
the elementary dyadic lower bound for the supplied shell endpoint.
The bit-length interpretation, eventual parameter ranges, analytic
supply, probability laws, expected work and shared-rank discussion
are ordinary proofs in this note, not Lean consequences.
