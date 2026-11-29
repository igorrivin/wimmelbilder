# A quantitative nonnegative bound for complementary block labels

For the [growing block square source](growing-block-square-source.md),
let the two blocks have size $k\ge3$. Every completion with

$$
 e_A=(2k+1+r)/2,\qquad e_B=(2k+1-r)/2,
 \qquad 3\le r\le2k-2,\quad r\text{ odd},
$$

fails global nonnegativity. This is a finite inequality for the actual
source parameters, not a limiting assertion about a fixed configuration.
It does not exclude reducible completions, early factors, or a readout
using a smaller actual generated-unit rank.

The proof first bounds an arbitrary common translation of two separated
blocks. It then compares this bound with the source's exact integer
product divisibility. All arguments here are ordinary mathematics; no
new Lean claim or numerical experiment is used.

## 1. The general translated problem

Put $s=2k$. Let $c_1,\ldots,c_s$ be distinct real offsets, partitioned
into two blocks of size $k$, with every offset in block $A$ smaller
than every offset in block $B$. Set

$$
 D=\max_i c_i-\min_i c_i\ge1,\qquad
 C_i=M+c_i,\qquad L=M+\min_i c_i>0.
$$

Consider a real monic polynomial $F$ of degree $2s+2$, with constant
term one, whose remainders modulo $Y^2+C_iY-1$ are
$Y^{s+1+r}$ in block $A$ and $Y^{s+1-r}$ in block $B$.
The asserted quantitative necessary condition is

$$
 F\ge0\text{ on }\mathbb R
 \quad\Longrightarrow\quad
 L\le\max\left\{10r(D+1),\ (5D)^{2k/(r-1)}\right\}.
$$

In particular, throughout the stated range of $r$,

$$
                       F\ge0\quad\Longrightarrow\quad L\le(5D)^k.
$$

No integrality or modular-root premise is needed for this part.

For $y>0$, write

$$
 z=y^{-1}-y,\qquad w=y+y^{-1}=\sqrt{z^2+4},
 \qquad \bar y=-y^{-1}.
$$

The two values $y,\bar y$ have the same $z$ and opposite $w$.
The Laurent polynomial $F(y)/y^{s+1}$ has the unique form

$$
             \frac{F(y)}{y^{s+1}}=\frac{w\mathcal A(z)+\mathcal B(z)}2,
$$

where $\deg\mathcal A,\deg\mathcal B\le s$ and the leading
coefficient of $\mathcal A$ is two. This follows by pairing the
Laurent powers under $y\mapsto-y^{-1}$; the leading and constant
coefficients of $F$ give its two extreme powers.

Define the integer polynomials, for odd $r$,

$$
 V_r(z)=y^{-r}-y^r,\qquad
 U_r(z)=\frac{y^r+y^{-r}}{y+y^{-1}}.
$$

Their degrees are $r$ and $r-1$. In particular $V_r$ has leading
coefficient one and only positive nonzero coefficients. One direct
verification is to use the recurrence $T_0=2$, $T_1=z$,
$T_{j+1}=zT_j+T_{j-1}$: its odd terms are $V_j$.

Let $\mathcal P(z)=\prod_i(z-C_i)$. Evaluation at the two roots
of each quadratic gives

$$
 \mathcal A=2\mathcal P+U_r,\qquad
 \mathcal B=\beta\mathcal P+\mathcal R,
 \qquad \deg\mathcal R<s,
$$

for some real $\beta$, where $\mathcal R(C_i)=-V_r(C_i)$ in
block $A$ and $\mathcal R(C_i)=V_r(C_i)$ in block $B$.
Here $r-1<s$ is essential. Since $s+1$ is odd, nonnegativity of
$F$ at both $y$ and $\bar y$ implies the exact inequality

$$
                 |\mathcal B(z)|\le\sqrt{z^2+4}\,[2\mathcal P(z)+U_r(z)]
                 \qquad(z\in\mathbb R).
$$

The coefficient $\beta$ is unrestricted in the following argument.
Thus the result covers every completion parameter, before any modular
congruence is imposed.

## 2. A fixed odd coefficient from divided differences

Let $\mu=s^{-1}\sum_i c_i$ and put $x=z-M-\mu$. The centered
nodes $a_i=c_i-\mu$ lie in $[-D,D]$. Write

$$
 P(x)=\prod_i(x-a_i),\qquad
 q(x)=\mathcal B(M+\mu+x)=\beta P(x)+R(x).
$$

The coefficient of $x^{s-1}$ in $P$ is zero. Hence this odd
coefficient of $q$ is independent of $\beta$ and equals that of
$R$. Put $n=s-1=2k-1$ and
$P_B(x)=\prod_{j\in B}(x-a_j)$.

Because $r<n$, the top coefficient of the interpolating polynomial
$R$ is minus twice the leading coefficient of the degree-below-$k$
interpolant to

$$
                         \frac{V_r(M+\mu+x)}{P_B(x)}
$$

at the $A$ nodes. Indeed, if that smaller interpolant is $T$, then
$R=V_r(M+\mu+x)-2P_B T$ has exactly the required values.

Remove the fixed sign $(-1)^k$ of $P_B$ on the $A$ interval.
Every derivative of $V_r(M+\mu+x)$ is nonnegative there, and
the function $\prod_{j\in B}(a_j-x)^{-1}$ has positive derivatives.
The divided-difference mean-value formula, retaining just the term
that differentiates the reciprocal product, gives

$$
 |[x^n]q|
 \ge 2\binom{2k-2}{k-1}\frac{L^r}{D^{2k-1}}.
$$

For completeness, the derivative term divided by $(k-1)!$ is

$$
 \sum_{m_1+\cdots+m_k=k-1}
       \prod_{j=1}^k(a_j-x)^{-m_j-1}.
$$

There are $\binom{2k-2}{k-1}$ terms. Every positive distance
in this expression is at most $D$, and $V_r(M+\mu+x)\ge L^r$
on the $A$ interval. This proves the displayed bound with its
actual constant; it is not a root-separation asymptotic.

## 3. A finite-difference contradiction above the threshold

Suppose $L\ge10r(D+1)$. On $|x|\le4D$, the corresponding
$z$ is positive and at most $L+5D$. Also

$$
 |P(x)|\le(5D)^{2k},\qquad 2\sqrt{z^2+4}\le3L.
$$

If $\lambda=(z+\sqrt{z^2+4})/2$, then
$1<\lambda\le z+1$ and

$$
 \sqrt{z^2+4}\,U_r(z)=\lambda^r+\lambda^{-r}<3L^r.
$$

The last inequality follows from
$(5D+1)/L<1/(2r)$ and $(1+1/(2r))^r<2$.
Consequently the necessary nonnegative inequality bounds

$$
                \sup_{|x|\le4D}|q(x)|
                \le3L^r+3L(5D)^{2k}.
$$

The odd part $q_o(x)=(q(x)-q(-x))/2$ has degree exactly $n$,
with leading coefficient $[x^n]q$, and its supremum does not exceed
that of $q$. Take its exact $n$th finite difference at the $n+1$
equally spaced points in $[-4D,4D]$. The mesh is $8D/n$; the sum
of the absolute finite-difference weights is $2^n$. Therefore

$$
 \sup_{|x|\le4D}|q(x)|
 \ge n!\left(\frac{4D}{n}\right)^n|[x^n]q|
 >2\binom{2k-2}{k-1}\left(\frac43\right)^n L^r
 >9L^r.
$$

Here $n!>(n/3)^n$, for example by integrating $\log x$ and using
$e<3$; $k\ge3$ gives the final strict inequality. Combining the
upper and lower bounds yields

$$
                          L^{r-1}<\frac{(5D)^{2k}}2.
$$

This proves the quantitative bound in Section 1. Its simpler
$L\le(5D)^k$ consequence uses $r\ge3$, $r\le2k-2$, $D\ge1$,
and the elementary inequality $5^k>40(k-1)$ for $k\ge3$.

## 4. The actual source cannot lie below that bound

Use the literal source notation

$$
 A_i=M+d_i,\quad B_j=M+Gq_j,\quad
 K=\prod_{i,j}(Gq_j-d_i),\quad q_{\max}=\max_jq_j.
$$

Thus $L=M+d_{\min}$ and $D=Gq_{\max}-d_{\min}$. The source's
integer ideal criterion says that both $\prod_iA_i$ and
$\prod_jB_j$ are positive multiples of $K$. Every $B_j$ exceeds
every $A_i$, so their products differ by a positive multiple of
$K$. A telescoping product estimate gives the useful stronger bound

$$
 K\le\prod_j B_j-\prod_i A_i
                  \le kD(L+D)^{k-1}.
$$

This uses the full block certificate, beyond individual row
divisibility. Meanwhile the actual source choices satisfy

$$
 K>G^{k^2},\qquad D<Gq_{\max},\qquad
 G>(2Nq_{\max})^k,\qquad q_{\max}\le(2k+1)N.
$$

Indeed $G>d_i$ and $q_j\ge2$ imply each cross difference exceeds
$G$. The chosen $w_i\ge2N$ and $a>q_{\max}$ give
$d_i=1+aw_i>2Nq_{\max}$, and $G$ is a multiple of
$\prod_i d_i$.

If $L\le(5D)^k$, these inequalities imply

$$
 G^{k-1}<k\,2^{k-1}5^{k(k-1)}q_{\max}^{k^2-k+1},
$$

and hence

$$
 \left(\frac{2N}{5}\right)^{k(k-1)}
          <k\,2^{k-1}q_{\max}
          \le k\,2^{k-1}(2k+1)N.
$$

This is impossible for $k\ge3$ and $N\ge5k$. To see the constants
directly, $k(k-1)-1\ge k+2$, so the left side divided by $N$ is
at least $(2/5)(2k)^{k+2}$, which exceeds
$k2^{k-1}(2k+1)$. The source's small-prime preprocessing ensures
a much stronger lower bound on $N$.

Thus no actual source translation, including any alternative positive
lift in its entire CRT progression, admits a globally nonnegative
completion for these complementary labels. The exchanged labels obey
the same result, either by reversing the two signs in Section 2 or by
reciprocity. No preservation of the public root under reciprocity is
needed.

## 5. Scope of the exclusion

The argument concerns this source's separated blocks and its actual
integer product certificate. It is not a prohibition on other dense
block geometries or exponent patterns. It makes no assertion for
$r\ge2k-1$. The adjacent $r=1$ labels have their separate
[central-label exclusion](central-block-label-exclusion.md).

The [complementary norm calculation](complementary-block-admission.md)
separately treats reducibility. In particular a nonnegative-family
exclusion alone does not discard the reducible component route or
stronger generated-rank tests. All public source choices and the full
conditional private-root fibers remain exactly those of the growing
source; no new conditioning or success probability is introduced here.
