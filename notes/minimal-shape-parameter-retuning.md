# Retuning the private-shape parameter to 12004

The complete retuned descent remains valid with

$$
 \kappa=12004,\qquad q_*=8192,\qquad b_0=100,
 \qquad b_v(N)=\lceil N^{1/3922}\rceil.
$$

With the original certificate and square-root reconstruction fully
charged, its expected total bit work is

$$
 L_N[1/3,C_{12004}],\qquad
 C_{12004}=\frac{24120}{1-2^{-1/3}},\qquad
 116917<C_{12004}<116918.
$$

This changes the executable private-shape size and raw-value cap.
It improves the complete leading constant, not the one-third growth
exponent. The new order-fiber reader is not used. The number 12004 is
the least integer satisfying the **retained sufficient conductor
inequality**, not a lower bound on admissible algorithms or on every
possible use of the primary character estimate.

The starting proof is the
[retuned construction](retuned-descent-parameters.md), together with
the [smaller-pool estimate](top-pool-second-moment.md) and its
[complete cost ledger](reduced-pool-bootstrap-cost.md). The imported
source is the November 26, 2026
[multilevel manuscript](https://crypto.sjtu.edu.cn/factoring.pdf),
SHA-256
`2b534eaf77fb2b9712018879059d8d4667c40c0a4adf2fff90efc22fb356cfc9`.
The checks below use its actual Appendix A--F formulas, rather than
invoking numerical statements with their old constants unchanged.
The existing [concentration repair](multilevel-concentration-input-review.md)
is retained.

## 1. The actual executable changes

Keep the definitions

$$
 n=\mathrm{bitlength}(N),\quad m_b=\mathrm{bitlength}(n),\quad
 d=\min\{d\ge3:d\text{ odd},\ d^3m_b\ge n\},\quad
 J=2^{m_b^2},\quad U_*=6q_*=49152.
$$

Use the new integer $k=12004d$ in **every** dependent operation:
private-shape tests, point and search caps, row-attempt limits,
retained-atom ceilings and fixed-width private records. Define

$$
 e_B=100dm_b,\quad B=2^{e_B},\quad
 e_0=\left\lfloor\frac{n-5}{2k}\right\rfloor-1,
$$

$$
 e_{i+1}=\max\left\{e_B,
       \left\lceil\frac{e_i+2dm_b}{8192}\right\rceil\right\},
 \qquad Y_i=2^{e_i},\quad V_i=Y_i^6.
$$

Keep the initial, strictly decreasing and depth guards before writing
the powers. The field windows remain the same formulas, evaluated at
the new $V_0$:

$$
 M=\lfloor N^{1/d}\rfloor,\quad E=2^{d^2m_b},\quad
 W=M^2V_0^2E^4,\quad H=2^{d+20}d^{10}WE^4.
$$

No power-of-two property of $\kappa$ is used: the original source
itself takes $\kappa=10^7$. Integer division in $e_0$ and the
product $k=\kappa d$ are the relevant operations.

For every fixed positive $\kappa$, $e_0/e_B=\Theta(d)$.
The unclamped recurrence has fixed point
$2dm_b/(8192-1)<e_B$, and ceiling errors sum geometrically.
Consequently changing $\kappa$ changes only the bounded term in

$$
 j=\frac{\log d}{\log8192}+O(1)
   =\frac{\log D}{39\log2}+O(1),\qquad
 D=\frac{\log N}{\log\log N}.
$$

The analytic choices remain $A=4^{j+10}=D^{2/39+o(1)}$ and
$m=\lceil1000A\rceil$. These are proof parameters, not executed
loops. All sufficiently large inputs pass the scale guards, and
the existing total backup handles the remaining sizes.

## 2. Geometry, value laws and density

Write $\lambda=\log\log N$ and
$\Lambda_b=(\log2)dm_b\sim\Lambda(N)$.
The exact exponent definition still gives
$Y_0\le E^{1/(2\kappa)}$ and
$\log Y_0=(1/(2\kappa)+o(1))\log M$.
The parameter-sensitive margins in the source's rational geometry
and one- and two-value comparisons are

$$
 1-\frac6{12004}>0,\qquad
 4-\frac1{12004}>0,\qquad
 4-\frac1{24008}>0.
$$

Thus $V_i^2/M$ is exponentially small on the $d\Lambda_b$ scale,
and the normalized distributional errors
$E^{-4+1/\kappa}e^{O(\Lambda_b)}$ and
$E^{-4+1/(2\kappa)}e^{O(\Lambda_b)}$ still vanish on that scale.
The exact finite coefficient laws and root-conditioning factors
are unchanged. In particular the proof does not condition away
rejected fields or replace an actual value predicate by a density.

The source mesh satisfies $\log K=o(\log B)$ and
$K\log B/Y_i^2\to0$ uniformly down to $Y_i=B$.
The rational smoothness range remains
$u_r\le(2/b_0+o(1))d$, so its density lower bound
$e^{-\Lambda_b}$ and common-environment failure
$\exp(-(8b_0-1+o(1))\Lambda_b)$ remain valid.
All auxiliary top-band conditions retain
$\log Y_0/\Lambda_b\to\infty$; the changed fixed factor
$1/(2\kappa)$ does not alter this divergence.

For the algebraic values, the source's exact window calculation is

$$
 \log_2(32(d+2)(2H+1)M)
 \le (11+6/12004)d^2m_b+O(d+\log d)<12d^2m_b.
$$

Together with the actual cutoff recursion, including its clamped
last step, it gives $u\le6q_*d=49152d$. The retained value scale
also gives $u\ge cd$ for a fixed positive $c$. Divisions by roots,
parent primes and the prescribed endpoint cutoffs leave the
uniform ranges $u\asymp d$ and $\log y\gg d\lambda$.
The same smooth-number and short-interval estimates therefore
give the unchanged executable lower bound

$$
 p_{\mathrm{den}}=2^{-49162dm_b}.
$$

For the incoming large-mean calculation, put
$\xi_i=\log Y_i/\Lambda_b\ge100+o(1)$. The source's same-level
bound has exponent at least

$$
 11\xi_i-1-\frac{2(12+6\xi_i)}{100}-o(1),
$$

which at $\xi_i=100$ is $1086.76-o(1)>1000$.
This calculation uses the density of that level, not the worst
density divided by an unrelated smallest box. Hence the normalized
incoming second moments remain $D^{O(1)}$ and their accumulation
through $O(\log D)$ levels remains subleading.

The initialization height guards also survive: $\log H=O(d^2m_b)$
and $\log M=O(d^2m_b)$, whereas $\log N\asymp d^3m_b$.
Thus $8MH<N$ and $2H+1<N$ eventually, retaining the actual rejection
bound $(2H+1)^{-1}$.

## 3. Character ranges, concentration and propagation

The only close numerical restriction involving $\kappa$ in this
retained character argument is the rational lower-endpoint bound.
For $K_{\max}=4Y^{12}$ and $x_{-,r}\ge cM/Y_0^7$, it is

$$
 \frac{2\log K_{\max}}{\log x_{-,r}}
 \le\frac{12}{\kappa-7/2}+o(1).
$$

At $\kappa=12004$ the limiting coefficient is $24/24001$ and

$$
 \frac1{1000}-\frac{24}{24001}
       =\frac1{24001000}>0.
$$

This fixed strict margin absorbs the constant in
$8R^2\le x^{1/1000}$ uniformly eventually. The large-conductor
argument of source Lemma C.11 and the reviewed variable-endpoint
argument therefore retain their $R^{-2/3}$ tail. The algebraic
conductor ratio remains $(6+o(1))/d\to0$.

For the small-conductor argument, the unchanged ranges are

$$
 x_{-,F}\ge x_{+,F}^{1/2},\quad
 \frac{(\log y)^2}{\log x_{+,F}}\gg\lambda,\quad
 u\asymp d\gg\lambda^5,\quad
 (\log x)^{21}\le y\le x^{1/100}.
$$

In particular $11+6/12004<12<100$ preserves the comparison
$\log(HM)\le d\log Y$. Fixed divisor and near-zero cutoffs
cost $o(d\log Y)$. The reviewed Drappeau estimate, including its
exceptional-character case, retains $e^{-cD^{1/4}}$ for a fixed
$c>0$. No exceptional character is discarded.

Since $q_*$ is unchanged, all exponent comparisons in the retuned
proxy proof are unchanged:

$$
 4m\gamma_{\max}\log(2z)=D^{-3/13+o(1)},\quad
 \eta_{\mathrm{FO},U}\le D^{-1/39+o(1)},\quad
 A^5/d=D^{-1/13+o(1)}.
$$

The Bonferroni order still multiplies by
$A^4(\log D)^4$. Its factorial tail and finite-pattern lengths
have the same positive powers of $D$ separating them. Fix the
uniform density constant first, then enlarge the fixed analytic
cutoff constants as in the concentration repair. This retains the
inverse-density correction to source (C.34), the normalized
$D^{-1/39+o(1)}$ moment bound, and failure $D^{-10A}$ from
$1000/39>10$. The second-moment residual remains
$D^{-4A+O(1)}$, because

$$
 D^{1/4}\gg D^{1/6}\lambda^2\gg A(\log D)^2.
$$

Thus baseline failure $D^{-3A}$ and incoming failure $D^{-2A}$
are retained. The actual square-root propagation recurrence
continues to lose negligible top mass, using
$A/2^j=D^{1/39+o(1)}$ and
$\log T=O((\log D)^2)$. No stronger propagation rule is assumed.

The smaller-pool proof uses only these estimates, the actual raw
two-point law, and fixed $\log Y_0/\log Y_1\le Cq_*$. Its unspecified
polynomial exponent may change, but $J=2^{m_b^2}$ still dominates
every fixed power of $D$. Its rejected-field term remains negligible
because $\log U=O(\Lambda_b)$ and $\log H\gg\Lambda_b$.

## 4. Private shapes and exact child caps

The source's full separation inequality, not just its asymptotic
version, survives. With $k=12004d$,

$$
 16(2Y_0)^{2k}
 =2^{4+2k\lfloor(n-5)/(2k)\rfloor}
 \le2^{n-1}\le N.
$$

The companion lower bound on $Y_0^k$ in source Appendix D.4
likewise follows from the floor inequality. The exact counting
of coprime prime products, distinct modular quotients and unique
shortest vectors is unchanged. The dense good-prime population
still exceeds its square-class count: after preprocessing,
$\omega(N)\le\log N/\log B$, while
$\omega(N)/\log Y_0=O(\kappa/\log\log N)\to0$.
Thus the original explicit probability

$$
 p_*=[128k^2(64n)^{2k}]^{-1}
$$

applies, with $\log p_*^{-1}=(24008+o(1))\Lambda_b$.
The public pool is fixed before private roots. The root-fiber
argument and conservative history-uniform epoch success $1/128$
are unchanged.

For the recursive operands, $e_0>e_B$ gives the exact source
bounds

$$
 12d^2m_b\le\frac{6(n-5)}{\kappa b_0},\qquad
 6de_0\le\frac{3(n-5)}\kappa-6d.
$$

Consequently every admitted raw value satisfies

$$
 \log_2|F(P)|
 <\frac{153}{50\cdot12004}\log_2N
 <\frac1{3922}\log_2N,
$$

where the last strict inequality is the exact comparison

$$
 153\cdot3922=600066<600200=50\cdot12004.
$$

Use the actual integer-root cap $b_v(N)=\lceil N^{1/3922}\rceil$,
and retain $b_s(N)=\lceil\sqrt{2N}\rceil$. All calls still check
$2\le m<N$, with zero and one handled directly. The factored value
is the raw form value, not its expanded monic norm. It has fewer
than $n$ value bits, retaining the actual child-incidence ceiling
$M_c=n+1$, including even valuations and pass-through states.

## 5. Complete work and closure

Recompute all Appendix F caps with the new $k$, $Y_0$ and actual
pool. As logarithmic coefficients of $\Lambda_b$, the same proof gives

$$
 r=101,\qquad s=r+2\kappa+10=24119,\qquad v=49162.
$$

The retained column, atom and lifting-precision coefficients remain
$r$; failed trees are discarded. Shape attempts and search states
have coefficient $s$, point proposals $v$, and all raw proposals
$s+v$. The character-prime bit bound and direct-call count still
have coefficient $2/3$: their factorial depends on $d$, and the
remaining field heights have polynomial bit length.

The five direct-work bounds remain

$$
 3r,\quad s+v+100,\quad s+v+2r,\quad28,\quad12r+100.
$$

The actual rational and algebraic recursive call counts therefore
give the safe complete ledger

$$
 (a_0,a_1,a_2)=(73484,24120,73282).
$$

Every failed proposal, field scan, local-state archive, character,
certificate and original reconstruction is included. The call
expectations are conditional on the history immediately before
each actual smaller-input call. The proof does not require
independence of duration and success.

The two child-scale ratios now tend to $2^{-1/3}$ and
$3922^{-1/3}$. The closure threshold is

$$
 \max\left\{73484,
       \frac{24120}{1-2^{-1/3}},
       \frac{73282}{1-3922^{-1/3}}\right\}.
$$

The middle term is binding. For a rational verification,
$3922>15^3$ gives $3922^{-1/3}<1/15$, and

$$
 73484<110000,\qquad
 15\cdot73282=1099230<1540000=14\cdot110000.
$$

Both other thresholds are therefore below $110000$.
Exact cubes give

$$
 2(116917-24120)^3-116917^3=-4360576067<0,
$$

$$
 2(116918-24120)^3-116918^3=6298574552>0.
$$

Hence $116917<C_{12004}<116918$, and 116918 is the least
integer strict comparison for this ledger.

The [same-program endpoint proof](closed-descent-ledger-constant.md)
applies to this newly fixed executable program: every fixed
$C>C_{12004}$ has strict slack, a finite comparison multiplier
handles the exceptional input range, and neither is an instruction
or oracle. Taking the infimum of the resulting limit-superior
bounds proves $L_N[1/3,C_{12004}]$. The outer factor worklist,
restarts and total trial-divisor backup remain fully charged.

## 6. What minimality does and does not mean

In the retained geometric range $\kappa>6$, the sufficient inequality
satisfies

$$
 \frac{12}{\kappa-7/2}<\frac1{1000}
 \quad\Longleftrightarrow\quad\kappa>12003.5.
$$

Thus 12004 is its least integer choice. This restriction comes
from the particular proof of source Lemma C.11. That proof imposes
$8R^2\le x^{1/1000}$ to handle both separated frequencies and
values below Harper's cutoff; it does not prove this condition
necessary. In particular its displayed below-cutoff contribution
is $4R^2x^{-p/1000}$ with $p=12/5$, and the spacing condition is
a separate requirement. Repricing those two requirements is a
possible further character-analysis improvement. No such changed
character theorem is assumed here, and no algorithmic lower bound
is inferred from the number 12004.

This is an ordinary arithmetic and complete-cost proof using the
reviewed external construction. It does not claim a new Lean
analytic theorem, a new growth exponent or a practical runtime
estimate. The finite comparisons above are exact integer arithmetic;
no numerical factoring or performance experiment is used.
