# The two endpoint complementary labels are irreducible

The repaired interleaved source also excludes reducibility at the two
endpoints not covered by its earlier exact-degree argument. Together
with that argument, every natural complementary label is irreducible
for every integer completion parameter when $k\ge3$. This is an ordinary algebraic
statement. It supplies no admission probability and does not exclude a
smaller rank for the actual supplied unit group.

## 1. The source and a positive leading coefficient

Use the [repaired source](interleaved-gcd-repair-source.md), optionally
with the [prime filter](interleaved-prime-support-budget.md). Let
$k\ge3$, $s=2k$, and let the distinct prime factors of $N$ exceed
$16k^2+5$. The actual coefficients have the form

$$
 A_i=m_0+aQw_i',\qquad B_i=A_i+1,\qquad
 w_i'=r_i'+4N\bigl(i+(2k+1)i^2\bigr),
 \qquad 1\le r_i'<N,
$$

where $m_0,a,Q$ are positive integers. The unfiltered source has
$Q=1$. The argument permits every positive repaired multiplier and
every positive CRT translation; it does not require a full lcm or a
small support budget. Write $C_1,\ldots,C_s$ for all the $A_i,B_i$,
and put

$$
 \ell=A_1,\quad D=B_k-A_1,\quad p_1=\sum_i C_i,
 \quad M(Z)=\prod_i(Z-C_i),\quad
 H(Y)=\prod_i(Y^2+C_iY-1).
$$

The literal ruler gives

$$
 \ell>8aQN(k+1)>128k^3,\qquad
 D<16aQN k^3<2k^2\ell,\qquad p_1<6k^3\ell.
$$

For odd $r\ge1$, define

$$
 V_r(Z)=y^{-r}-y^r,\qquad
 U_r(Z)=\frac{y^r+y^{-r}}{y+y^{-1}},\qquad Z=y^{-1}-y.
$$

These are monic integer polynomials of degrees $r$ and $r-1$.
For $Z>0$, $V_r(Z)\ge Z^r$. The acquired scalar ideal certificate
gives an integer interpolant $R_r$, of degree below $s$, with values
zero at every $A_i$ and $V_r(B_i)$ at every $B_i$.

The actual ordering is
$A_1<B_1<A_2<B_2<\cdots<A_k<B_k$. Consequently $M'(B_i)>0$,
and Lagrange interpolation gives

$$
 c_r:=[Z^{s-1}]R_r
   =\sum_i\frac{V_r(B_i)}{M'(B_i)}>0.
$$

In particular $R_r$ has exact degree $s-1$. The same formula for
$r=1$ is a positive integer, so $c_1\ge1$. Since $B_i\ge\ell$,

$$
                         c_r\ge\ell^{r-1}c_1\ge\ell^{r-1}.
$$

These statements use the integral block certificate, not an assumption
about numerical conditioning of the interpolation.

## 2. The necessary low-degree norm remainder

For a monic constant-one completion $F$ of degree $2s+2$, the seed
remainders have norm one. Every monic irreducible factor $f$ therefore
has $f(0)=\pm1$ and
$\mathrm{Res}(f,Y^2+C_iY-1)=\pm1$. The polynomial

$$
 R_f(Z)=\mathrm{Res}_Y(f(Y),Y^2+ZY-1)
$$

has exact degree $\deg f$. Its values at all $s$ distinct integer
nodes have one common sign: the extreme nodes differ by more than
four, and every other node is more than two from at least one extreme.
Opposite values $1,-1$ would make that node difference divide two.
Thus $\deg f\ge s$.

If $F$ is reducible, it has exactly two irreducible factors counted
with multiplicity. Their norms are

$$
 R_f=\epsilon+MU,\qquad R_g=\epsilon+MV,
 \qquad \deg U+\deg V=2.
$$

It follows that

$$
       \mathrm{rem}_M\frac{R_F-1}{M}=\epsilon(U+V)
$$

has degree at most two. This necessary condition allows repeated
factors. We use its coefficient of $Z^{s-1}$ below.

## 3. The endpoint $r=s-1$

The exponents are $e_A=s$, $e_B=1$. Put $R=R_{s-1}$,
$V=V_{s-1}$ and $J=R(R-V)/M$. Every monic constant-one completion
is uniquely

$$
 F_t=H(Y)(Y^2+tY+1)+Y^{s+1}(Y^{s-1}+R(Y^{-1}-Y)).
$$

Here $t$ is the original completion parameter. The
[literal complementary norm identity](complementary-block-admission.md)
is

$$
 R_{F_t}=1+M\bigl[(Z^2+4)U_{s-1}-J+t(V-2R)\bigr]
              +M^2(Z^2+4-t^2).
$$

The first bracket has degree $s$ and leading coefficient one.
Before subtracting $M$, its coefficient of $Z^{s-1}$ is
$t(1-2c_{s-1})$: $U_{s-1}$ is even and $\deg J\le s-2$.
Hence reducibility would force

$$
                       p_1+t(1-2c_{s-1})=0.
$$

But $c_{s-1}\ge\ell^{s-2}>p_1$, by the bounds in Section 1.
Thus its only rational candidate satisfies

$$
                         0<t=\frac{p_1}{2c_{s-1}-1}<1.
$$

No integer parameter is reducible.

## 4. The endpoint $r=s+1$

Now $e_A=s+1$, $e_B=0$. Put $R=R_{s+1}$, $V=V_{s+1}$,
$c=c_{s+1}$ and $J=R(R-V)/M$. The convenient monic expression is

$$
 F_t=H(Y)(1+tY)+Y^{s+1}(Y^{s+1}+R(Y^{-1}-Y)).
$$

Its second term supplies the leading term of degree $2s+2$.
If $\tau$ denotes the parameter in the original normalization
$(Y+\tau)YH+P_e$, then

$$
                               t=\tau+p_1.
$$

This is an integer reparameterization. The original modular congruence
must be shifted accordingly; the present exclusion concerns every
integer $t$ before any modular gate.

Let $L_{s+2}(Z)=y^{s+2}+y^{-s-2}$. Direct multiplication of the two
quadratic conjugates gives

$$
 R_{F_t}=1+M\bigl[L_{s+2}-ZR-J+t(V-2R)\bigr]
                 +M^2(1-Zt-t^2).
$$

For completeness, write

$$
 \begin{aligned}
 M&=Z^s-p_1Z^{s-1}+q_2Z^{s-2}-q_3Z^{s-3}+\cdots,\\
 R&=cZ^{s-1}+dZ^{s-2}+\cdots,\\
 h_2&=p_1^2-q_2,\qquad h_3=p_1^3-2p_1q_2+q_3.
 \end{aligned}
$$

Here $h_2,h_3$ are the positive complete homogeneous symmetric
polynomials of degrees two and three in the $C_i$. In particular
$h_2\le p_1^2$ and $h_3\le p_1^3$.
Since $V=Z^{s+1}+(s+1)Z^{s-1}+\cdots$,

$$
 J=-cZ^s-(d+cp_1)Z^{s-1}+\cdots.
$$

Also $L_{s+2}=Z^{s+2}+(s+2)Z^s+\cdots$. Monic division by
$M$ therefore makes the coefficient of $Z^{s-1}$ in the norm
remainder equal to

$$
             p_1c+h_3+p_1(s+2)+t(h_2+s+1-2c).
$$

Its vanishing would imply

$$
 2t-p_1=
 \frac{2h_3+p_1h_2+p_1(3s+5)}{2c-h_2-s-1}.
$$

The source bounds give

$$
 c\ge\ell^s>2p_1^3,
$$

because $p_1<6k^3\ell$ and
$\ell^{s-3}\ge\ell^3>(128k^3)^3>432k^9$.
For $p_1\ge s\ge6$,

$$
 2h_3+(p_1+1)h_2+p_1(3s+5)+s+1
 \le3p_1^3+4p_1^2+6p_1+1<4p_1^3<2c.
$$

Thus the displayed fraction is strictly between zero and one.
The integer $2t-p_1$ cannot have that value. This endpoint is
irreducible for every integer parameter too.

## 5. Scope of the completed range

The transformation $F(Y)\mapsto Y^{2s+2}F(-1/Y)$ preserves monicity,
constant one and integer irreducibility, and exchanges the two
complementary exponent labels. It need not preserve the modular root
at one. It proves the exchanged endpoint assertions without such an
assumption.

Combining Sections 3–4 with the source's earlier exact-degree proof
covers every odd $1\le r\le s+1$. All natural complementary
completions of the repaired or prime-filtered interleaved source are
irreducible, for every integer parameter. No full-lcm lower bound is
used. The [integral-coefficient inequality](interleaved-integral-height-exclusion.md)
separately excludes every nonnegative completion in this menu.
Neither result excludes a
directly measured smaller supplied-group rank, another helper family,
other exponent labels, or an early proper-gcd exit.
