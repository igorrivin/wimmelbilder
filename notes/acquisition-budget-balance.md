# The acquisition costs behind the one-third scale

The retained descent cost proof has a cubic balance before its
backward concentration argument is applied. Its explicit factor
base, private-shape acquisition and smoothness-based proposal cap
lead to the scalar comparison

$$
 \inf_{d,b>0}
 \max\left\{b,\ d\log n,
       \frac{cn}{db}\log\left(2+\frac{cn}{db}\right)\right\}
 =\Theta_c\left(n^{1/3}(\log n)^{2/3}\right)
$$

for each fixed $c>0$. Here $n$ is the input bit length and
$b=\log B$ is the logarithm of the bottom factor-base bound.
The variables in this minimization are a relaxation of the
actual algorithmic parameters.

This is a limitation of a retained sufficient cost surrogate.
It is not a lower bound on the actual expected running time,
the actual probability of a smooth value, or factoring algorithms
that acquire different relations. The proof below also does not
assert that every choice of $d,b$ satisfies the source estimates.

The current complete bound remains the
[separate-character retuning](rational-character-range-retuning.md),
$L_N[1/3,C_{4504}]$ with
$C_{4504}=9120/(1-2^{-1/3})$. This note neither changes that
algorithm nor improves its leading constant.

## 1. The three terms come from actual source formulas

All logarithms below are natural. Write
$n=\mathrm{bitlength}(N)$, $\lambda=\log n$ and
$m_b=\mathrm{bitlength}(n)$. Thus
$\log N=(\log2)n+O(1)$ and $m_b=\Theta(\lambda)$.
Fix the source constant $\kappa>0$ and put $k=\kappa d$.

The primary construction is the November 26, 2026
[multilevel manuscript](https://crypto.sjtu.edu.cn/factoring.pdf),
SHA-256
2b534eaf77fb2b9712018879059d8d4667c40c0a4adf2fff90efc22fb356cfc9.
The formula locations below refer to that pinned version, not
to a possibly changed document at the same URL.
The [complete smaller-pool ledger](reduced-pool-bootstrap-cost.md)
and [parameter audit](retuned-descent-parameters.md) explain how
these source quantities enter the recursive cost proof.

**The base is explicitly written and processed.**
Source (F.3), page 98, supplies the column ceiling

$$
 \mathscr C=2B+2+J(dB+1+t^*+L_D^*).
$$

The direct-work expression (F.9), page 100, includes $B^3$,
$(\mathscr C+1)^3$ and a proposal term containing $B$.
It pays for base-prime enumeration, the roughness-test product,
column registration and dense elimination. Consequently its
displayed logarithmic budget contains a positive constant
multiple of $b=\log B$. The explicit base enumeration and
roughness product support this term; the upper ceiling (F.3)
does not mean that every possible ideal slot is populated.
No smaller base-processing bound is substituted in the
retained ledger.

**The private shape has an explicit acquisition cap.**
Source Section 5 and Appendix D.4, pages 83--84, use

$$
 p_*=\frac1{128k^2(64n)^{2k}},\qquad
 R_{\mathrm{shape}}
       =\left\lceil\frac{32(\mathscr C+1)}{p_*}\right\rceil.
$$

In particular,

$$
 \log p_*^{-1}
   =2\kappa d\log(64n)+2\log(\kappa d)+\log128.
$$

Equations (F.5) and (F.11), pages 98 and 101, charge the resulting
searches and actual smaller-integer calls. For fixed $\kappa$,
this supplied cap contributes the scale $d\lambda$.
The source proves $p_*$ as a success lower bound; it does not
prove that this is the actual success probability. Thus its
inverse is a paid sufficient cap, not a necessary expected
number of trials.

**The smoothness parameter contains the original input scale.**
Source (B.2)--(B.4) and Proposition B.1, pages 35--37, have

$$
 M=\lfloor N^{1/d}\rfloor,\qquad V=Y^6,\qquad
 x=MV/8,\qquad Y\ge B.
$$

The rational numerator is tested for $B$-smoothness on a fixed
relative interval at scale $x$. At the top, division by the
prescribed prime removes only one of the six powers of $Y_0$.
In the range $d=o(n)$,
$\log M=(\log N)/d+O(1)$. Hence a fixed positive constant
$c$ can be chosen so that the relevant rational smoothness
parameter obeys

$$
                         u_r\ge \frac{cn}{db}.
$$

The algebraic envelope does not remove this contribution.
The exact coefficient windows (B.4) give

$$
 \begin{aligned}
 \log(HM)
 &=3\log M+12\log Y_0+8d^2m_b\log2+O(d+\log d)\\
 &=\left(3+\frac6\kappa\right)\frac{\log N}{d}
       +8d^2m_b\log2+O(d+\log d).
 \end{aligned}
$$

Here the second equality uses the actual formula for $Y_0$
from (F.1). The one-value scale in (B.32), page 47, is
$X_i=16(d+2)hM V_i^d$, with $h=2H+1$.
This explains why the original condition $d^3m_b\ge n$
was useful: it permits the $n/d$ contribution to be bounded
by a constant multiple of $d^2m_b$. Decreasing $d$ requires
repricing that input contribution; it cannot simply be
discarded from the old envelope.

Lemma B.14, pages 55--56, uses
$\rho_D(u)\ge(2u)^{-2u}$ to obtain a uniform proposal-density
lower bound. The proposal cap in (4.7), with its proof in
Appendix D.3, is proportional to the inverse of such a
lower bound, up to its stated failure-budget factors.
Using that same sufficient estimate at an unreduced parameter
$u$ therefore budgets a logarithmic smoothness loss of order
$u\log(2u)$. The rational and algebraic tests are both charged;
ignoring the extra algebraic loss only weakens the comparison
below.

This last statement is about retaining the estimate and cap
recipe. The fixed program's specialized density bound
$2^{-(U_*+10)dm_b}$ was proved at its balanced degree and
cutoffs. We do not claim that this same expression remains
valid for arbitrary $d,b$, or that the actual density cannot
be better than the elementary lower bound.

## 2. Exact minimization of the relaxed lower envelope

For fixed $c>0$ and $n\ge3$ define

$$
 v=\frac{cn}{db},\qquad
 \mathcal B_c(n;d,b)=
       \max\{b,\ d\lambda,\ v\log(2+v)\}.
$$

This drops fixed multiplicative constants and other positive
cost contributions from the preceding sufficient accounting.
It is a lower envelope of those comparison budgets, not of
actual running times. Replacing $v$ by any $u\ge v$ can only
increase it, since $u\log(2+u)$ is increasing on $u>0$.

There is an exact description of the real-variable minimum.
For $t>0$, put

$$
 f_n(t)=\frac{cn\lambda}{t^2}
                \log\left(2+\frac{cn\lambda}{t^2}\right).
$$

The function $f_n$ is continuous and strictly decreasing,
from infinity to zero. There is a unique positive $t_n$
with $f_n(t_n)=t_n$. If $\mathcal B_c(n;d,b)\le t$, then
$b\le t$ and $d\le t/\lambda$, so $v\ge cn\lambda/t^2$.
It follows that $f_n(t)\le t$, hence $t\ge t_n$.
Conversely the explicit choice

$$
                         b=t_n,\qquad d=t_n/\lambda
$$

makes all three terms equal to $t_n$. Thus the infimum
in the opening display is attained in this relaxation.

For a direct asymptotic lower bound, write
$\Phi=n^{1/3}\lambda^{2/3}$ and suppose
$t=\mathcal B_c(n;d,b)<\Phi$; otherwise there is nothing
to prove. Then

$$
 v\ge\frac{cn\lambda}{t^2}
      >c n^{1/3}\lambda^{-1/3}.
$$

For all sufficiently large $n$, depending only on $c$,
$\log(2+v)\ge\lambda/4$. Therefore

$$
 t\ge v\log(2+v)
      \ge\frac{cn\lambda^2}{4t^2},
 \qquad
 t\ge(c/4)^{1/3}\Phi.
$$

This proves the lower bound, with the harmless alternative
constant one when $t\ge\Phi$.

The matching upper comparison must specify the smoothness
parameter as well. Take

$$
 d=(n/\lambda)^{1/3},\qquad
 b=\Phi,\qquad
 u=v=c(n/\lambda)^{1/3}.
$$

Then $b=d\lambda=\Phi$ and

$$
                    u\log(2+u)=(c/3+o(1))\Phi.
$$

Hence $\mathcal B_c=O_c(\Phi)$. Rounding $d$ to an odd
integer and $b/\log2$ upward changes this order by no more
than a fixed factor. This establishes feasibility for the
scalar comparison, not a new source theorem for those
rounded parameters. The already proved source uses the
same orders, with its separate fixed constants and guards.

The exact fixed-point description also identifies the scalar
leading coefficient. The proved bounds give $t_n=\Theta_c(\Phi)$,
so

$$
 \frac{cn\lambda}{t_n^2}
       =\Theta_c\left((n/\lambda)^{1/3}\right),\qquad
 \log\left(2+\frac{cn\lambda}{t_n^2}\right)
       =\frac{\lambda}{3}+o(\lambda).
$$

Multiplying $f_n(t_n)=t_n$ by $t_n^2$ therefore yields

$$
 t_n^3=\left(\frac c3+o(1)\right)n\lambda^2,\qquad
 t_n=(c/3)^{1/3}n^{1/3}(\log n)^{2/3}(1+o(1)).
$$

This coefficient belongs only to the displayed relaxed
surrogate. Fixed source constants and the other complete
cost terms were omitted from it; it is not a new
leading constant for a factoring algorithm.

The [finite Lean companion](acquisition-budget-minimax-formalization.md)
proves the exact lower-bound and attainment argument for any loss
monotone on positive arguments and any supplied positive fixed point.
The logarithmic fixed-point existence and asymptotic calculation
above, and the interpretation of the source costs, remain ordinary
mathematics.

## 3. What must change to obtain a smaller exponent

Suppose the desired complete bound is
$n^{g(n)+O(1)}$, where $g(n)\ge1$ eventually, with logarithmic scale

$$
                              W=g(n)\log n.
$$

The eventual lower bound on $g$ absorbs the additional fixed
polynomial factor into $O(W)$.

If the three acquisition contributions above continue to be
budgeted in the retained way and all are $O(W)$, then the
scalar result forces

$$
                    g(n)=\Omega\left((n/\log n)^{1/3}\right).
$$

Equivalently, base allocation would require $b=O(W)$,
the supplied private-shape cap would require $d=O(g)$,
and the rational smoothness parameter would still satisfy

$$
                u_r\ge \Omega\left(\frac{n}{g(n)^2\log n}\right).
$$

The retained $u\log(2u)$ budget cannot fit a smaller $W$.
This does not rule out a better actual probability estimate
or a different acquisition algorithm.

A tensor or shared-model construction must therefore reduce
at least one charged contribution in this comparison:

- replace the explicit factor-base enumeration and its
  associated processing cost;
- acquire the required private-root incidence with a better
  total cost than the current private-shape cap;
- replace the separately paid smoothness/search loss by a
  proved better joint acquisition bound.

Reducing one term is necessary to escape this particular
balance, not sufficient to establish a new complete bound.
The replacement still has to supply the actual relations,
their conditional private-root law, all coefficient and
representation sizes, and every failed attempt.

The backward square-root propagation and the growth
$A\asymp4^j$ impose further constraints in the current proof.
Improving only that propagation while retaining the three
budgets above cannot lower their scalar minimum. This
identifies an earlier acquisition issue; it is not a
lower bound for propagation methods or factoring.
