# A larger rational-character range and a smaller descent constant

The rational and algebraic character estimates need different
conclusions. Respecting this distinction permits the executable choices

$$
 \kappa=4504,\qquad q_*=4097,\qquad b_0=100,\qquad
 b_v(N)=\lceil N^{1/1471}\rceil.
$$

With the original certificate and reconstruction fully charged, the
resulting fixed algorithm has expected bit work

$$
 L_N[1/3,C_{4504}],\qquad
 C_{4504}=\frac{9120}{1-2^{-1/3}},\qquad
 44207<C_{4504}<44208.
$$

The previous [12004 retuning](minimal-shape-parameter-retuning.md)
gave $L_N[1/3,24120/(1-2^{-1/3})]$, with constant between 116917
and 116918. This changes actual acquisition parameters and improves
the complete leading constant. It does not change the one-third
growth exponent or substitute a new reader into the old cost ledger.

The imported construction is the November 26, 2026
[multilevel manuscript](https://crypto.sjtu.edu.cn/factoring.pdf),
SHA-256
2b534eaf77fb2b9712018879059d8d4667c40c0a4adf2fff90efc22fb356cfc9.
The primary character input is
[Harper, Proposition 2, equation (4.1)](https://doi.org/10.1112/S0010437X15007782),
in the reviewed PDF with SHA-256
0c7b5ae046c368820cf3d6b0ea713dd8d215e92c935fb7aa0cfe1b16a077c47f.
The [concentration review](multilevel-concentration-input-review.md)
and its correction of source (C.34) remain necessary inputs.
These are ordinary analytic proofs, not a kernel verification of
the external construction.

## 1. Separate frequency spacing from the small-value contribution

For one common complex sequence $|a_n|\le1$, put

$$
 S(\theta)=\frac1{\Psi(x,y)}
       \sum_{\substack{n\le x\\P^+(n)\le y}}a_ne(n\theta).
$$

Harper's proposition applies when $(\log x)^{21}\le y\le x^{1/100}$,
the frequencies are $1/x$-separated modulo one, and
$\delta>x^{-1/1000}$. Its large-value count is

$$
 \#\{\theta:|S(\theta)|\ge\delta\}
 \ll_\epsilon \delta^{-2-20(1-\alpha)-\epsilon}
       (\log x)^{3+32(1-\alpha)+\epsilon},
$$

where $\alpha=\alpha(x,y)$ is the actual smooth-number saddle.
All source endpoint ranges eventually satisfy $1-\alpha\le1/100$.
Take $\epsilon=1/100$. The exponent of $\delta^{-1}$ is at most
$221/100$, and the logarithmic exponent is less than four.

Reduced fractions with denominators $R<r\le2R$ number at most
$4R^2$ and have separation at least $1/(4R^2)$. For
$\delta_0=x^{-1/1000}$ and fixed $\nu>221/100$, layer cake gives

$$
 \begin{aligned}
 \sum_\theta |S(\theta)|^\nu
 &\le4R^2\delta_0^\nu+
 C_\nu(\log x)^4\int_{\delta_0}^1
                \delta^{\nu-221/100-1}\,d\delta\\
 &\ll_\nu4R^2x^{-\nu/1000}+(\log x)^4.
 \end{aligned}
$$

The primary estimate is used only above its actual cutoff.
Below it the number of frequencies pays the whole contribution.
Sufficient conditions are therefore

$$
                  4R^2\le x,\qquad
                  4R^2x^{-\nu/1000}=O(1).
$$

In particular a fixed strict upper bound
$\log(8K_{\max}^2)/\log x<\nu/1000<1$ supplies both conditions
uniformly eventually for all conductor blocks. The source's
stronger condition $8R^2\le x^{1/1000}$ is not necessary here.

Primitive Gauss sums and character orthogonality give

$$
 \frac1{\varphi(r)}
       \sum_{\chi\text{ primitive}}|S(\chi)|^2
       \le\frac1r
          \sum_{\substack{b\bmod r\\ \gcd(b,r)=1}}|S(b/r)|^2.
$$

Hölder over the at most $4R^2$ fractions then proves

$$
 \sum_{R<r\le2R}\frac1{\varphi(r)}
       \sum_{\chi\text{ primitive}}|S(\chi)|^2
       \ll_\nu(\log x)^4R^{1-4/\nu}.
$$

All constants depend only on the fixed moment and the already
specified analytic ranges. No number of blocks or coefficient
positions has been treated as a constant.

## 2. Use the endpoint moment only on the rational side

Take $\nu_r=8/3$ for rational characters and keep
$\nu_F=12/5$ for algebraic characters. The conductor powers
are respectively $R^{-1/2}$ and $R^{-2/3}$.

The variable-endpoint proof is unchanged for either moment.
On one dyadic endpoint range, decompose a prefix into binary
blocks. At a fixed level, independently signed sums of the
blocks form one common bounded coefficient sequence, and their
expected squared sum is the sum of the block energies.
The primary theorem therefore applies before averaging the
signs; the number of blocks introduces no factor. The level
and Cauchy--Schwarz losses, followed by the dyadic endpoint
sum, retain the source's safe logarithmic power seven.
The normalization uses its verified
$\Psi(X/2,y)\asymp\Psi(X,y)$ comparison.

Let $a(r),b(r)$ denote the source's deterministic primitive
energies with endpoint maxima. Summing rational dyadic blocks
now gives the weighted bound actually required:

$$
 M_a=\sum_{r\le K_{\max}}\sqrt r\,a(r)
 \ll(1+\log x_+)^7(1+\log K_{\max})\le D^C.
$$

At exponent $1/2$ the weighted sum need not decay to infinity.
It is truncated at the actual conductor ceiling, and the
additional logarithm is polynomial in $D$.

The algebraic small-conductor estimate, including the
exceptional-character case, still gives
$\epsilon_F=\exp(-cD^{1/4})$. Combining it with the retained
$R^{-2/3}$ tail at $R_0=\epsilon_F^{-1/4}$ gives exactly

$$
                         M_b=\sum_s\sqrt s\,b(s)
                              \le D^C\epsilon_F^{1/24}.
$$

The auxiliary sign sequences for endpoint maxima are not
inserted into the small-conductor theorem.

Source Lemma C.12 retains its exact imprimitive factors.
The exceptional parent-band contribution in (C.58) now obeys

$$
 \frac{\sqrt{2U_0}}{|J|}M_b
       \sum_{r\ge U_0}\sqrt r\,a(r)\omega_J(r)
        \le D^C M_b U_0^{-1/2}.
$$

Here $|J|\gg U_0/\log U_0$,
$\omega_J(r)\le\log K_{\max}/\log U_0$, and $M_a\le D^C$.
This explicitly replaces its former $U_0^{-2/3}$ bound.
The entire convolution is still at most $D^CM_b$.
Its rational-principal companion uses only the unchanged
algebraic energies. Thus every later nonprincipal term in
C.6 keeps the algebraic exponential saving; the proof does
not assume the old rational tail power.

## 3. The new rational endpoint range

The actual source bounds $K_{\max}=4Y^{12}$ and
$x_{-,r}\ge cM/Y_0^7$ give

$$
 \frac{2\log K_{\max}}{\log x_{-,r}}
       \le\frac{12}{\kappa-7/2}+o(1).
$$

At $\kappa=4504$ the limiting coefficient is $24/9001$.
The rational moment allows $(8/3)/1000=1/375$, with margin

$$
                  \frac1{375}-\frac{24}{9001}
                          =\frac1{375\cdot9001}>0.
$$

This fixed margin absorbs the constant factors and uniform
lower-order terms in both spacing and the small-value estimate.
The algebraic ratio remains $(6+o(1))/d\to0$, so its retained
$12/5$ moment has a separate strict margin.

All other $\kappa$-dependent source checks in the
[preceding audit](minimal-shape-parameter-retuning.md) still hold:
$1-6/4504>0$, $11+6/4504<12$, and

$$
 E^{-4+1/4504}e^{O(\Lambda)}\to0,\qquad
 E^{-4+1/9008}e^{O(\Lambda)}\to0.
$$

The exact one- and two-value laws retain their conditioning
factors. Rational supply, initialization heights and the
original private-root law are unchanged.
The small algebraic conductor ranges retain
$x_{-,F}\ge x_{+,F}^{1/2}$,
$(\log y)^2/\log x_{+,F}\gg\log\log N$ and $u\asymp d$.

In the retained geometric range $\kappa>6$, the new sufficient
conductor inequality is equivalent to $\kappa>4503.5$.
Thus 4504 is its least integer choice. This is not an intrinsic
limit on the primary theorem or on possible factoring algorithms.

## 4. Descent ratio 4097 and its larger proof moment

Set $q_*=4097$ and $U_*=6q_*=24582$, keeping $b_0=100$.
Use the same actual integer definitions

$$
 k=\kappa d,\quad e_B=100dm_b,\quad
 e_0=\left\lfloor\frac{n-5}{2k}\right\rfloor-1,\quad
 e_{i+1}=\max\left\{e_B,
       \left\lceil\frac{e_i+2dm_b}{4097}\right\rceil\right\}.
$$

The degree rule, smaller pool $J=2^{m_b^2}$, coefficient-window
formulas and all scale guards remain the same, evaluated at
the new constants. The integer division requires no
power-of-two property of $q_*$.

Put

$$
 \eta=\frac{\log4}{3\log4097}<\frac1{18},\qquad
 j=\frac{\log D}{3\log4097}+O(1),\qquad
 A=4^{j+10}=D^{\eta+o(1)}.
$$

The close proxy exponent is

$$
 \delta=\frac13-6\eta
       =\frac{\log(4097/4096)}{3\log4097}>0.
$$

The elementary inequalities
$\log(1+1/4096)>1/4097$ and $\log4097<13$ give

$$
                       \delta>\frac1{159783}>\frac1{200000}.
$$

Choose the proof moment $m=\lceil2^{21}A\rceil$.
It is analytic only and does not multiply an executed cap.
The growing-moment and finite-pattern checks are

$$
 \begin{aligned}
 4m\gamma_{\max}\log(2z)&=D^{-1/3+2\eta+o(1)}=o(1),\\
 \eta_{\mathrm{FO},U}&\le D^{-\delta+o(1)},\\
 A^5/d&=D^{-1/3+5\eta+o(1)}=o(1).
 \end{aligned}
$$

Keep the factor $A^4(\log D)^4$ in the Bonferroni order.
Its factorial tail dominates $mC_\rho\Lambda+\log K$,
and its pattern-size logarithm is $o(d\log Y)$.
The value-law error after an $m$th root has negative
logarithm of order $D^{2/3-\eta+o(1)}\lambda\gg\Lambda$.
Fixed analytic cutoff constants are enlarged after the density
constant, as in the corrected centering argument.

The normalized moment is consequently at most
$D^{-1/200000}$ eventually. Since
$2^{21}>10\cdot200000$, Markov at threshold $1/4$ gives
failure $D^{-10A}$ beyond one uniform threshold.
The remaining residual comparisons retain

$$
 D^{1/4}\gg D^{1/6}\lambda^2\gg A(\log D)^2,\qquad
 A\log D=o(\Lambda).
$$

Thus baseline failure $D^{-3A}$ and incoming failure
$D^{-2A}$ survive. Actual backward propagation still uses
the square-root recurrence; it closes because
$A/2^j=D^{\eta/2+o(1)}$ dominates the logarithmic losses.

The density proof now gives $u\le24582d$ and the actual
proposal bound $p_{\mathrm{den}}=2^{-24592dm_b}$.
Its same-level large-mean inequality is unchanged.
All incoming and density constants may depend on the new
fixed parameters. The executed pool still dominates every
fixed power of $D$, and its rejected-field loss is unchanged
on the required scale. None of these means or exponents is
an input oracle.

## 5. Raw operands, full costs and the binding comparison

The private-shape proof retains
$16(2Y_0)^{2k}\le N$, its companion lower product bound and
the dense-prime square-class comparison. Its leading loss is
$(9008+o(1))\Lambda$. The pool precedes the private roots,
and the conservative history-uniform epoch success $1/128$
is retained.

Every admitted raw value satisfies

$$
 \log_2|F(P)|
 <\frac{3+6/100}{4504}\log_2N
 =\frac{153}{225200}\log_2N
 <\frac1{1471}\log_2N,
$$

because $153\cdot1471=225063<225200$.
Execute $b_v(N)=\lceil N^{1/1471}\rceil$ and keep
$b_s(N)=\lceil\sqrt{2N}\rceil$. Every recursive call still
requires an actual integer strictly below $N$, with zero
and one handled directly. The raw form value is factored,
not its expanded monic norm; the incidence bound $M_c=n+1$
therefore remains valid.

All field, row, search, retained-state and character caps
are recomputed. The logarithmic coefficients are

$$
 r=101,\qquad s=r+2\kappa+10=9119,\qquad v=6q_*+10=24592.
$$

The five direct-work bounds remain
$3r$, $s+v+100$, $s+v+2r$, $28$ and $12r+100$.
The safe complete recurrence coefficients are accordingly

$$
                         (a_0,a_1,a_2)=(33914,9120,33712).
$$

They include all failed trees and proposals, sequential
scans, actual recursive calls, state archiving, original
characters, certificate and square-root reconstruction.
No new reader is substituted, and no unspecified polynomial
degree is assigned to a different relation algorithm.

The complete comparison threshold is

$$
 \max\left\{33914,
       \frac{9120}{1-2^{-1/3}},
       \frac{33712}{1-1471^{-1/3}}\right\}.
$$

The rational-coordinate term binds. Since $1471>11^3$ and
$11\cdot33712=370832<400000$, both other thresholds are below
40000. Exact cubes give

$$
 2(44207-9120)^3-44207^3=-880130737<0,
$$

$$
 2(44208-9120)^3-44208^3=643756032>0.
$$

Thus 44208 is the least integer strict comparison for this
ledger. Every fixed $C>C_{4504}$ closes the recurrence
for this same newly fixed program. The
[endpoint argument](closed-descent-ledger-constant.md) then
gives $L_N[1/3,C_{4504}]$ by a limit superior.
Finite backup, restarts, all smaller-input calls and the
outer factor worklist remain paid. No analytic threshold
or input-dependent tolerance becomes an executable oracle.

Within the retained choices $b_0=100$, rational moment
$8/3$, algebraic moment $12/5$, and the conservative
fourth-logarithm proxy estimate, the integer constraints
are $\kappa\ge4504$ and $q_*\ge4097$. The rational-child
coefficient $2\kappa+112$ is increasing. The chosen point
attains the corresponding least comparison threshold
with both other terms strictly below it. It therefore
minimizes this displayed maximum within that restricted
parameter family, not among different analytic estimates,
base constants or factoring algorithms.

All source, analytic and complete-cost claims here remain
ordinary mathematics. No whole-algorithm Lean theorem is
asserted. The finite comparisons use exact integer arithmetic;
no factoring or performance experiment is involved.

The [finite ledger companion](separate-character-ledger-formalization.md)
checks the supplied rational cutoff $\kappa\ge4504$, the two cube
brackets, and the equivalence of all three strict ledger comparisons
to the integer bound $C\ge44208$. The analytic estimates, acquisition
costs and endpoint argument above are outside that finite scope.
