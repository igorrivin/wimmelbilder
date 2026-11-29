# Parameter tuning inside the current multilevel parent epoch

The [S-unit atom readout](s-unit-relation-readout.md) now replaces the
square certificate priced here. The three-term calculation below
records the original construction. The
[algebraic-value calculation](algebraic-value-acquisition-scale.md)
gives the current retained cost after that replacement.

The reviewed [multilevel construction](recursive-factorization-bootstrap.md)
has a concrete three-way cost balance. Freeing its degree and factor-base
cutoff does not lower the one-third exponent while retaining its present
base construction, unconditional square certificate, and uniform-point
rational smoothness search. This is a statement about those operations
and their proof estimates, not a lower bound for integer factoring.

Write $L=\log N$, $d\ge3$ for the odd degree, and $b=\log B\ge1$.
Up to constants and lower-order logarithmic factors, the relevant
logarithmic work budget is at least

$$
 \Phi_L(d,b)=\max\left\{
 b,\ d\log(d+1),\
 \frac{L}{db}\log\left(2+\frac{L}{db}\right)
 \right\}.
$$

The precise optimization proved below is

$$
 \inf_{d\ge3,\ b\ge1}\Phi_L(d,b)
   =\Theta\!\left(L^{1/3}(\log L)^{2/3}\right).
$$

This necessary ledger already has the source's exponent. Additional
pool, tree, matrix and reconstruction costs can only enlarge a proof
budget which retains these three charges.

## 1. Where the three charges come from

The primary source is [*Provable Integer Factorization via Multilevel
Descent: Approaching Heuristic Bounds*](https://crypto.sjtu.edu.cn/factoring.pdf),
PDF SHA-256
`2b534eaf77fb2b9712018879059d8d4667c40c0a4adf2fff90efc22fb356cfc9`.
References below use its equation numbers. We do not assert that all
free choices of $d,b$ satisfy its other analytic hypotheses.

**Explicit base work.** The program enumerates the primes at most $B$
and constructs their product; its rational roughness test and matrix
bounds also retain this base. On a branch which reaches the epoch,
writing that base already takes $\exp(\Omega(b))$ work. Sections F.3
and F.7 explicitly charge the base and its columns. A different
implicit representation would be a new operation, not a parameter
substitution in this one.

**Unconditional square certification.** Equation (E.12) chooses
$S=(2d)!T^4$ and a prime in $(2^{S-1},2^S]$. Thus one such prime has
$S+O(1)$ bits, with

$$
                 \log S\ge\log((2d)!)=\Omega(d\log(d+1)).
$$

This is charged bit length, not a unit-cost large integer. It comes
from the source's uniform exceptional-zero control, followed by its
specific Chebotarev sampler. Equations (E.25) and (F.4) retain it in
the complete cost. This observation is restricted to that certificate
constructor; it does not rule out a smaller certificate.

**The rational eligibility test.** At a bottom active level the source
has $M=\lfloor N^{1/d}\rfloor$, $V=Y^6$, and $Y\ge B$.
The rational value is constrained to a fixed-ratio interval of size

$$
            X_r=MV/8,\qquad
            u_r=\frac{\log X_r}{\log B}
              \ge\frac{L}{db}+6-O(1/b).
$$

Proposition B.1 compares the actual number of rationally eligible
points, on its common good environment event, with
$V^2\rho_r/(\ell\log B)$; the geometric candidate population is
$\asymp V^2/\ell$. Here
$\rho_r=\#([X_r/2,X_r]\cap S_B)/X_r$.
Consequently uniform geometric proposals pay a rational eligibility
factor of order $\rho_r/\log B$ before any algebraic smoothness or
child-success condition is imposed.

If a retuned schedule has no internal active level, the top request
has the same charge after its prescribed parent-prime division.
Indeed $p\le2Y_0$, $V_0=Y_0^6$ and
$X_r/p\ge MY_0^5/16$, so its smoothness parameter is at least
$L/(db)+5-O(1/b)$. The individual top count in B.1 again gives a
proposal fraction of order its cofactor density divided by $\log B$.
Thus the ledger does not assume an internal level exists or omit the
top parent-prime division.

In the direct smooth-number range used by the source,

$$
 \log(1/\rho_r)
       =(1+o(1))u_r\log u_r\qquad(u_r\longrightarrow\infty).
$$

For bounded $u_r$ this contribution is bounded, which is harmless in
the displayed maximum. Retuning outside that analytic range would
require a replacement supply proof. Within it, preserving the present
uniform-point acquisition and its density-based retry analysis requires
the third charge in $\Phi_L$.

This last charge is not a lower bound on all possible early factor
exits or all proposals. It prices obtaining the rationally eligible
relations by the reviewed mechanism. A shared conditional sampler
which avoids scanning rejected candidates would change that mechanism
and must have its own complete work and distribution proof.

## 2. Exact growth-rate optimization of the ledger

Put $\Lambda=L^{1/3}(\log L)^{2/3}$ and $E=\Phi_L(d,b)$.
If $E>\Lambda$, the desired lower bound is immediate. Otherwise
$b\le E\le\Lambda$.

If $d<L^{1/4}$, then

$$
 u=\frac{L}{db}\ge\frac{L^{3/4}}\Lambda
   =\frac{L^{5/12}}{(\log L)^{2/3}},
$$

so $u\log(2+u)>\Lambda$ for all sufficiently large $L$, a
contradiction. Hence $d\ge L^{1/4}$. The second charge now gives
$d\le4E/\log L$. Therefore

$$
 u\ge\frac{L\log L}{4E^2}
       \ge\frac{L^{1/3}}{4(\log L)^{1/3}}
       \ge L^{1/4}
$$

eventually. Using the third charge once more,

$$
 E\ge u\log(2+u)
       \ge\frac{L(\log L)^2}{16E^2},
 \qquad E\ge16^{-1/3}\Lambda.
$$

Conversely choose an odd integer
$d\asymp(L/\log L)^{1/3}$ and $b\asymp\Lambda$.
Then $L/(db)\asymp d$, so all three charges are $O(\Lambda)$.
This proves the stated $\Theta$ result. The source's particular
$b=b_0d\,\mathrm{bitlength}(\mathrm{bitlength}(N))\log2$
has this growth rate. Adjusting its fixed constants can improve a
leading constant without changing that rate.

## 3. What a further scale change must replace

The three charges identify concrete alternatives to numerical retuning.
For example, a new unconditional certificate with polynomial bit length
would remove the factorial charge, but the remaining algebraic
smoothness and pool costs would still need to be reoptimized. A joint
rational-eligibility acquisition could remove the rejection charge,
but keeping the existing exponentially written base and character
primes would still charge their full sizes. Neither change can be
declared a complete improvement before the other parent costs are paid.

The same caution applies to reusing one field, atom factor records,
or the positive child profiles. Such reuse can reduce call counts and
leading constants. To lower the growth exponent, the modified parent
epoch must acquire and certify its actual relations with a smaller
total budget, while preserving the prescribed-parent and actual-child
laws used in the backward argument. Repeating the already acquired
smaller-input recursion does not alter this parent ledger.
