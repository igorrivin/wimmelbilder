# Retuning the multilevel descent parameters

The smaller field pool can be combined with smaller fixed descent and
private-shape constants. The resulting complete recursive algorithm,
retaining the source's original character certificate and algebraic
square-root readout, has expected bit work

$$
                         L_N[1/3,200000].
$$

The later [exact ledger closure](closed-descent-ledger-constant.md)
sharpens this to $L_N[1/3,C_*]$ for the same fixed algorithm, where
$C_*=32880/(1-2^{-1/3})$ and $159379<C_*<159380$.
The executable construction and all analytic estimates below are
unchanged; the earlier $200000$ comparison remains a convenient
strict-slack proof.

The subsequent [private-shape audit](minimal-shape-parameter-retuning.md)
changes $\kappa$ to $12004$ and the actual raw-value cap to
$\lceil N^{1/3922}\rceil$. It rechecks all dependent ranges and gives
$L_N[1/3,24120/(1-2^{-1/3})]$. That is a separately specified
program; the proof below records the earlier $\kappa=16384$ choice.

This is an asymptotic leading-constant improvement within the reviewed
one-third-scale construction. It is neither an improved growth exponent
nor a numerical prediction for any particular input size. It does not
assign a numerical polynomial degree to Ge's algorithm. The earlier
[reduced-pool cost proof](reduced-pool-bootstrap-cost.md) remains a
separate result with the original descent constants.

The source is the November 26, 2026
[multilevel manuscript](https://crypto.sjtu.edu.cn/factoring.pdf), pinned
by SHA-256
`2b534eaf77fb2b9712018879059d8d4667c40c0a4adf2fff90efc22fb356cfc9`.
The source's proofs are used with the changed ranges verified below;
its numerical statements containing the old constants are not invoked
unchanged. In particular the proxy moment estimate is rederived with
a weaker decay rate and a larger constant moment multiplier. The
[concentration review](multilevel-concentration-input-review.md)
supplies the primary-source character estimates and the conservative
repair of (C.34).

## 1. Executable parameters and analytic parameters

Keep

$$
 n=\mathrm{bitlength}(N),\quad m_b=\mathrm{bitlength}(n),\quad
 d=\min\{d\ge3:d\text{ odd},\ d^3m_b\ge n\},\quad b_0=100.
$$

Replace the source's two fixed integers by

$$
             \kappa=16384,\qquad q_*=8192,\qquad U_*=6q_*=49152.
$$

Use the actual smaller pool $J=2^{m_b^2}$ and the same integer formulas

$$
 k=\kappa d,\quad e_B=b_0dm_b,\quad B=2^{e_B},\qquad
 e_0=\left\lfloor\frac{n-5}{2k}\right\rfloor-1,
$$

$$
 e_{i+1}=\max\left\{e_B,
            \left\lceil\frac{e_i+2dm_b}{q_*}\right\rceil\right\},
 \qquad Y_i=2^{e_i},\quad V_i=Y_i^6.
$$

Stop at the first $j$ with $e_j=e_B$. As in Appendix F, test the initial
and decreasing-scale guards before writing the powers. The fixed point
of the unclamped affine recurrence is $2dm_b/(q_*-1)<e_B$.
The ceiling adds a bounded error at each application, with a convergent
geometric sum. Since $e_0/e_B=\Theta(d)$, the resulting depth is

$$
 j=\frac{\log d}{\log q_*}+O(1)
   =\frac{\log D}{39\log2}+O(1),\qquad
 D=\frac{\log N}{\log\log N}.
$$

Thus the scales decrease and the source's $n+10$ depth guard passes
eventually. Keep its analytic amplification parameter, but change the
moment order:

$$
 A=4^{j+10}=D^{2/39+o(1)},\qquad m=\lceil1000A\rceil.
$$

The variables $A,m$ and the density proxy are used only in the proof.
The program does not enumerate the proxy modulus or compute analytic
means. All executable field, search, row, character and storage caps
use the new actual $J,\kappa,q_*,U_*$.

Write $\lambda=\log\log N$ and
$\Lambda_b=(\log2)dm_b\sim\Lambda=D^{1/3}\lambda$. The coefficient
windows remain exactly

$$
 M=\lfloor N^{1/d}\rfloor,\quad E=2^{d^2m_b},\quad
 W=M^2V_0^2E^4,\quad H=2^{d+20}d^{10}WE^4,\quad h=2H+1.
$$

Here $H$ is the source coefficient-window parameter, not an unacquired
height oracle. The rational environment and raw coefficient distribution
are otherwise unchanged.

## 2. Geometry, value distributions and uniform density

The changed constants retain the source's geometric and coefficient
estimates. First

$$
 \log Y_0=(1/(2\kappa)+o(1))\log M,\qquad
 Y_0\le E^{1/(2\kappa)},\qquad 1-6/\kappa>0.
$$

Consequently the rational-environment error controlled by $V_i^2/M$
is still exponentially small on the larger $d\Lambda_b$ scale.
With the source mesh $K=\lceil\exp(D^{1/6}\lambda^2)\rceil$,
$\log K=o(\log B)$ and $K\log B/Y_i^2\to0$ uniformly, including
the bottom level. These are the sieve and cell-width checks in B.2.
The rational smoothness arguments satisfy
$u_r\le(2/b_0+o(1))d$, so the same Dickman comparison gives
$\rho_{r,i},\rho_*,\rho_J\ge e^{-\Lambda_b}$. The factor
$1/\log Y_0$ in the aggregate top-prime count remains subleading.
The common environment therefore still has failure
$\exp(-(8b_0-1+o(1))\Lambda_b)$.

The one- and two-value lattice comparisons in B.3 use the unchanged
windows and their exact root-conditioning factors. Their relevant
normalized total-variation bounds contain

$$
 E^{-4+1/\kappa}e^{C\Lambda_b},\qquad
 E^{-4+1/(2\kappa)}e^{C\Lambda_b}.
$$

Both tend to zero exponentially on the $d\Lambda_b$ scale. Their
constants can depend on the fixed new $q_*,\kappa$, but not on a
field, point, root, level or input. The determinant cancellation and
primitive-point geometry used in B.4 and B.9 are algebraic identities
and keep the same bounds.

For completeness, the numerical density budget in B.14 is rederived.
The actual windows give

$$
 \log_2(32(d+2)hM)
 \le(11+6/\kappa)d^2m_b+O(d+\log d)<12d^2m_b.
$$

If $X_i$ is the source one-value envelope and $y_i=Y_{i+1}$, then

$$
 \log_2(2X_i)<6d(e_i+2dm_b),\qquad
 e_{i+1}\ge(e_i+2dm_b)/q_*.
$$

This includes the clamped last transition. Hence every required
one-point smoothness argument, before optional root or parent division,
has $u\le U_*d$. Its lower endpoint has $u\ge cd$ for a positive
fixed $c$: the retained value scale contains $Y_i^{6d}$ and
$y_i\le Y_i$. All endpoint and divisor shifts used in B.26--B.30
retain $u\asymp d$ and $\log y_i\gg d\lambda$.
Thus $u\le\exp(\sqrt{\log y_i})$, the required interval-length
conditions, and the smaller-endpoint saddle estimates hold uniformly.

The elementary inequality $\rho_D(u)\ge(2u)^{-2u}$ now yields

$$
 -\log c_\ell\le(2U_*/3+o(1))\Lambda_b.
$$

Combining it with rational density and denominator roughness gives the
actual candidate-proportion bound

$$
 \frac{\tau_\ell}{|\Omega_\ell|}
 \ge e^{-(1+2U_*/3+o(1))\Lambda_b}
 \ge p_{\rm den}:=2^{-(U_*+10)dm_b}.
$$

No sampled smoothness oracle replaces these predicates. The last
inequality retains a fixed positive margin. The stronger large-mean
calculation in D.1 also survives: with
$\xi_i=\log Y_i/\Lambda_b\ge100+o(1)$, use
$c_i^+=\min\{U_*,12+6\xi_i/b_0\}$ to get

$$
 \log\tau_\ell\ge
       (11\xi_i-1-2c_i^+/3-o(1))\Lambda_b\ge c\Lambda_b.
$$

The same-level incoming estimates B.11--B.13 use these densities and
the already verified value comparisons. Their normalized factors
remain $D^{O(1)}$ with a fixed, possibly changed exponent. The density
comparison through $O(\log D)$ levels costs
$\exp(O((\log D)^2))$, as before.

## 3. The changed proxy moment and unchanged baseline failure target

Retain the source's definitions $z=R=D^{8A}$,
$\Theta=\exp(D^{1/6}\lambda^2)$ and
$\eta=D^{-10A}/(C_gd\Theta)$. Retain its divisor cutoffs

$$
 \log U=C_U\log(2z)(\Lambda+A\log D),\qquad
 \log E_{\rm cut}=C_{\rm cut}\log(2z)(\Lambda+A\log D),
$$

and Bonferroni order

$$
 \nu=\left\lceil\frac{\log Y}{\lambda}
                            A^4(\log D)^4\right\rceil.
$$

Multiplication by $A^4(\log D)^4$ in this formula is essential.
First fix the uniform density constant
$c_{\min}\ge e^{-C_\rho\Lambda}$; then choose fixed
$C_U,C_{\rm cut}$ sufficiently large and
$b_0C_X>2C_\rho+20$. These are analytic constants fixed before $N$.
They may be enlarged for the new moment multiplier $1000$.

Put $a=2/39$. The actual checks replacing (C.38)--(C.39) are

$$
 4m\gamma_{\max}\log(2z)=D^{-1/3+2a+o(1)}
                         =D^{-3/13+o(1)}=o(1),
$$

$$
 \eta_{{\rm FO},U}\le D^{-1/3+6a+o(1)}
                           =D^{-1/39+o(1)},\qquad
 A^5/d=D^{-1/13+o(1)}.
$$

The first proves the growing-moment hypothesis of C.5, including its
use at $4m$. The second follows from C.19--C.20 with the source's
conservative fourth power of $\log(2z)$; no old $5/24$ decay is
claimed. The third proves

$$
 \log B_\nu=O((\log Y/\lambda)A^5(\log D)^5)
               =o(d\log Y).
$$

The factorial tail satisfies
$-\log E_\nu\gg mC_\rho\Lambda+\log K$ uniformly. Indeed at the
smallest $Y$ its order has size at least a constant times
$dA^4(\log D)^4$, while $m\Lambda=O(Ad\lambda)$;
larger $Y$ only improves the comparison. The retained cells have
$\log L_{\min}\gg d\log Y$. Also
$\log(UE_{\rm cut})=o(d\log Y)$ and
$\log\eta^{-1}=o(\log y)$. Thus every finite-pattern and direct
short-interval application retains its stated range. The transferred
total-variation term after an $m$th root is negligible: its negative
logarithm has order $d^2\lambda/m\gg\Lambda$.

Use the corrected centering inequality from the concentration review,
not the stronger uncorrected display (C.34). For

$$
 B_{\rm tail}=z^CU^{-1/\log z}+Uz/X_P+y^{-C_X},
$$

the sufficient bound is

$$
 \frac{|\mathbb Ef_P-\mathbb ED_P^U|}{c_P}
 \ll dD^{C_0}\eta+
           \frac{Cd}{c_{\min}}B_{\rm tail}
           +\frac{2\epsilon_1}{c_{\min}}.
$$

Choose $C_U>C_\rho+2$ in addition to the preceding requirements.
The three discarded-value terms are respectively bounded by
$e^{-(C_U-C_\rho+o(1))\Lambda}$,
$e^{-\Omega(d\log Y)}$ and
$e^{-(b_0C_X-C_\rho+o(1))\Lambda}$. Since
$A\log D=o(\Lambda)$, they and the endpoint errors give the same
sufficient centering error $D^{-9A}+e^{-c\Lambda}$.

Consequently the replacement for the source's moment conclusion is

$$
 \frac{\|D_P^U-a_P\|_m}{a_P}
       \le D^{-1/39+o(1)},\qquad
 \|\widetilde Z/\tau-1\|_m\le D^{-1/39+o(1)}.
$$

This weaker moment bound is sufficient because
$1000/39>10$. Markov at threshold $1/4$ gives failure at most
$D^{-10A}$ beyond one common threshold.

The second-moment residual still has the source's stronger target
$D^{-4A+O(1)}$. Its principal term depends on $z,R$ as before.
All remaining exponential comparisons are verified by

$$
 D^{1/4}\gg D^{1/6}\lambda^2\gg A(\log D)^2,
 \qquad A\log D=o(\Lambda),
$$

together with the finite-pattern estimates above. In particular the
thin-pair factor $\exp(CA(\log D)^2)/\Theta$ and
$\eta^{-2}\exp(-cD^{1/4}/24)$ are negligible on the required scale.
Thus the baseline conclusion remains $\Pr(|Z-\tau|>\tau/2)\le
D^{-3A}$, and transfer to the actual incoming measure remains
$D^{-2A}$.

## 4. Character ranges and propagation through the new depth

The conductor ceiling is still $K_{\max}=4Y^{12}$. For the rational
envelope of C.11 the exact sufficient ratio is

$$
 \frac{2\log K_{\max}}{\log x_{-,r}}
 \le\frac{12}{\kappa-7/2}+o(1)<\frac1{1000}.
$$

Indeed $12000<16384-7/2$. This strict margin absorbs the fixed
constants in $8R^2\le x^{1/1000}$. The algebraic ratio remains
$(6+o(1))/d\to0$. Consequently the already reviewed primary Harper
large-value estimate, its variable-endpoint argument, and the
conductor tail $R^{-2/3}$ apply on every actual range.

For the small-conductor estimate C.10, the same endpoints satisfy
$x_{-,F}\ge x_{+,F}^{1/2}$,
$(\log y)^2/\log x_{+,F}\gg\lambda$,
$u\asymp d\gg\lambda^5$, and
$(\log x)^{21}\le y\le x^{1/100}$. The bounds use fixed
$q_*,\kappa$ and $d\to\infty$, not their old numerical values.
For example $\log(HM)=(11+6/\kappa+o(1))d^2\lambda$
is smaller than $d\log Y$ at $\log Y\ge(100+o(1))d\lambda$.
The fixed cutoff $C_X\log y$ is $o(d\log Y)$. The primary
Drappeau estimate, including its exceptional-character branch,
therefore still yields $\epsilon_F=e^{-cD^{1/4}}$ for a positive
fixed $c$. The common-determinant calculation C.12 is unchanged.

Backward propagation uses $\epsilon=D^{-2A}$ and
$T=D^{O(j+1)}$. The sufficient decay is retained since

$$
 A/2^j=4^{10}2^j=D^{1/39+o(1)},\qquad
 \log T=O((\log D)^2).
$$

Applying the source's actual recurrence
$\delta_i\le\epsilon_i+4M_iK_i\sqrt{\delta_{i+1}}$
therefore makes the top lost mass smaller than every fixed power of
$D^{-1}$. No new linear-propagation assertion is needed.

The smaller-pool second-moment proof remains valid too. Its two-point
progression factors have logarithm $O(\log D)$ because
$\log Y_0/\log Y_1\le Cq_*$ and $q_*$ is fixed. All padding
widths have the same $d\log Y_0$ surplus. Thus its fixed exponent
$C_0$ may change, but $J=2^{m_b^2}$ still dominates $D^{C_0}$.
The rejected-field loss still obeys $U\rho=o(1)$ since
$\log U=O(\Lambda)$ and $\log H\gg d\Lambda$.

The private-shape proof needs only fixed $\kappa$, the unchanged exact
inequality $(2Y_0)^{2k}<N$, and a sufficiently large dense set of top
primes. Its class-count guard still holds eventually:
$\log Y_0$ dominates $\omega(N)$ because
$\omega(N)\le\log N/\log B$ and their ratio tends to infinity.
The leading shape loss is now $(2\kappa+o(1))\Lambda$.
The pool is chosen before the private roots; the conditional proper
factor law and the conservative epoch success $1/128$ are retained.

## 5. Actual recursive input caps and full cost

The unchanged integer windows give, on every admitted candidate,

$$
 \log_2|F(P)|\le12d^2m_b+6de_0
       <\frac{3+6/b_0}{\kappa}\log_2N
       <\frac1{4096}\log_2N.
$$

The final inequality is exact because $3+6/100<4$ and
$\kappa=4\cdot4096$. Thus use the executable cap
$b_v(N)=\lceil N^{1/4096}\rceil$, computed by integer-root
arithmetic; retain $b_s(N)=\lceil\sqrt{2N}\rceil$ for rational
coordinates. Both calls require an actual integer strictly below $N$.
Zero and one are handled directly. The value sent to the recursive
factorer is the raw form value, not its expanded monic norm. Its bit
length remains below $n$, so the same bound $M_c=n+1$ on all formal
child incidences, including even valuations, remains valid.

All search and storage formulas of the reduced-pool cost proof are
recomputed with these integers. The logarithmic coefficients are

$$
 r=101,\qquad s=r+2\kappa+10=32879,\qquad v=U_*+10=49162.
$$

| Acquired quantity | Coefficient of $\Lambda$, up to $o(1)$ |
|---|---:|
| Actual field pool $J$ | $0$ |
| Written base $B$ | $100$ |
| Column ceiling, retained atoms and lifting precision | $r$ |
| Private-shape attempts and total search invocations | $s$ |
| Point-proposal cap | $v$ |
| All raw point proposals | $s+v$ |
| Character-prime bit bound and direct-call count bound | $2/3$ |

The deeper level count still adds only $O((\log D)^2)=o(\Lambda)$
to the logarithms of tree sizes and caps. The larger analytic moment
multiplier is not an executed loop. The old certificate and original
square-root reconstruction are retained; their explicit F.8/F.9
bounds continue to price all bit operations.

In particular the five direct-work coefficients are bounded by

$$
       3r,\quad s+v+100,\quad s+v+2r,\quad28,\quad12r+100.
$$

Thus safe complete recurrence coefficients are

$$
 a_0=s+v+2r+1=82244,\qquad
 a_1=s+1=32880,\qquad a_2=s+v+1=82042.
$$

They include all failed trees, every recursive factorization call,
sequential field scans, saved local states, dense binary elimination,
factor-list processing, character arithmetic and root reconstruction.
No smaller pool or local algebra operation is being treated as a free
oracle. In particular the possible cost of Ge's algorithm is not part
of this explicit numerical ledger.

Set $C=200000$. The strong-induction inequalities have explicit slack:

$$
 a_0=82244<C,\qquad
 a_1+2^{-1/3}C<a_1+4C/5=192880<C,
$$

$$
 a_2+4096^{-1/3}C=a_2+C/16=94542<C.
$$

The recursion closure follows exactly the all-integer bootstrap:
conditional expected cost is charged at each actual smaller-input call,
epochs restart with the uniform success bound, and the finite trial
backup supplies total termination. Fixed strict margins absorb all
polynomial factors and uniform $o(1)$ terms beyond one threshold.
There are at most $2\,\mathrm{bitlength}(N)-1$ nodes in the outer
factor worklist. The finite exceptional inputs are covered by the
same total algorithm, not by assuming access to an analytic-threshold
oracle.

The construction and its complete cost are ordinary mathematics. No
new Lean complexity theorem, dependency installation or numerical
experiment is asserted by this note.
