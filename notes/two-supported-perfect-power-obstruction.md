# No perfect-power completion in the growing two-supported family

The [two-supported source](two-supported-exponent-source.md) has no
completion which is a perfect power over the rationals when $s\ge6$.
This strengthens the [square obstruction](two-supported-square-obstruction.md).
It holds for every integer common shift and arbitrary exceptional
increments, without a numerical exponent cap or a nonnegativity premise.

The conclusion below uses only the common slots and concerns a power
of the whole completed polynomial. A separate
[full-slot degree argument](two-supported-component-degree.md) shows
that every actual-source completion is squarefree for $s\ge6$,
so its integer critical-parameter family is empty as well. The
[generic critical-component algorithm](critical-component-completion.md)
remains valid, but supplies no candidates for this particular source.

## 1. The precise common-slot hypotheses

Let $s\ge6$. Suppose $F\in\mathbb Z[Y]$ is monic of degree
$2s+2$, has $F(0)=1$, and, for the common slots $i=3,\ldots,s$,
satisfies

$$
 k_i(Y)=Y^2+C_iY-1,\qquad C_i\ge2,\qquad
 |C_i-C_j|>2\quad(i\ne j),\qquad F(y_i)=y_i^{2b},
$$

where $b\in\mathbb Z$ and $y_i$ is the positive root of $k_i$.
Negative powers are integral because $y_i^{-1}=y_i+C_i$.
Every actual completion in the two-supported source has these
properties: its common-slot differences are $a(w_i-w_j)$, of
absolute value at least $a(N+1)>2$.

We prove that there are no integer $r\ge2$ and $K\in\mathbb Q[Y]$ with
$F=K^r$. No relation at either exceptional slot is needed.

## 2. The actual quadratic order has no missing unit generator

Fix an integer $C\ge2$, and let $y>0$ satisfy
$y^2+Cy-1=0$. The discriminant $C^2+4$ is strictly between
$C^2$ and $(C+1)^2$, so this is a quadratic field. Put

$$
 \mathcal O_C=\mathbb Z[y],\qquad
 \lambda=y^{-1}=C+y>1,\qquad D=C^2+4.
$$

Both $y$ and $\lambda$ are units of this order, of norm $-1$.
This is the explicit power-basis order; no maximal-order or
fundamental-unit algorithm is assumed.

Let $u>1$ be any unit of $\mathcal O_C$. Write $u=a+dy$ with
$a,d\in\mathbb Z$. Its conjugate is $u'=\pm u^{-1}$, since
the norm of an order unit is $\pm1$. The coefficient $d$ is
nonzero: a rational unit in this order is $1$ or $-1$.
Consequently

$$
                          |u-u'|=|d|\sqrt D\ge\sqrt D.
$$

If the norm is $-1$, this says
$u+u^{-1}\ge\sqrt D=\lambda+\lambda^{-1}$.
The function $x+x^{-1}$ is strictly increasing on $x>1$, so
$u\ge\lambda$. If the norm is $1$, then
$u-u^{-1}\ge\sqrt D>C=\lambda-\lambda^{-1}$, and the
strictly increasing function $x-x^{-1}$ gives $u>\lambda$.
Thus there is no unit in $(1,\lambda)$.

For any positive order unit, multiply by a suitable integer power
of $\lambda$ to put its real value in $[1,\lambda)$. It must
then equal one. Multiplying a negative unit by $-1$ gives the
complete classification

$$
                  \mathcal O_C^\times=\{\epsilon y^k:
                                 \epsilon\in\{1,-1\},\ k\in\mathbb Z\}.
$$

The argument concerns units in the actual order, which is exactly
where an integer polynomial in $y$ lies. It does not assert that
this order is maximal.

## 3. A perfect power forces one common integer power

Suppose $F=K^r$ with $r\ge2$. Adjusting the sign when $r$ is
even, take $K$ monic. A monic rational factor of a monic integer
polynomial has integer coefficients, so $K\in\mathbb Z[Y]$.
Its positive degree is at most $s+1$, and $K(0)=\pm1$.

In every common quadratic order,

$$
                              K(y_i)^r=y_i^{2b}.
$$

The right side is an order unit. Hence $K(y_i)$ itself is an
order unit: its inverse is
$K(y_i)^{r-1}y_i^{-2b}$ in that same order. Section 2 gives
$K(y_i)=\epsilon_i y_i^{\nu_i}$ with integral $\nu_i$.
Because $0<y_i<1$, comparison in the positive real embedding
forces

$$
                      r\nu_i=2b,\qquad \epsilon_i^r=1.
$$

In particular $r\mid2b$. Write $k=2b/r\in\mathbb Z$; it is
the same exponent in every common slot. If $r$ is odd, every
$\epsilon_i$ is one.

If $r$ is even, the signs must still agree. For two slots with
$\Delta=C_j-C_i$, the actual common quotient is

$$
 \mathbb Z[Y]/(k_i,k_j)
       \simeq(\mathbb Z/\Delta\mathbb Z)[Y]/(k_i).
$$

This follows from $k_j-k_i=\Delta Y$ and the unit identity
$Y(Y+C_i)=1$ modulo $k_i$. The right side is free with basis
$1,Y$ over $\mathbb Z/\Delta\mathbb Z$. Opposite signs in
$K=\epsilon_iY^k$ would give $2Y^k=0$, hence $2=0$ and
$\Delta\mid2$, contrary to the gap hypothesis. This argument
also applies to negative $k$, using the actual unit inverse.
Thus in every case there is one sign $\epsilon$ with

$$
                           K(y_i)=\epsilon y_i^k
                           \qquad(i=3,\ldots,s).
$$

## 4. The common remainder excludes every permitted positive degree

Put $m=s-2$, $d=2m$, and $G=\prod_{i=3}^s k_i$. Its constant
term is $(-1)^m$, so $Y$ is an integral unit modulo $G$.
Let $R_k$ be the unique integer representative of $Y^k$ of
degree below $d$, for any $k\in\mathbb Z$.

The common equations imply $G\mid K-\epsilon R_k$ over
$\mathbb Q[Y]$: the distinct irreducible quadratics are pairwise
coprime there. Since $\deg K\le s+1<d$, this forces
$K=\epsilon R_k$.

Here is the precise remainder information, also derived in the
[square proof](two-supported-square-obstruction.md). Define

$$
       \prod_{i=3}^s(1-C_i z-z^2)^{-1}
                         =\sum_{j\ge0}B_jz^j.
$$

Then $B_0=1$ and $B_j>1$ for $j\ge1$. Lagrange interpolation
at the distinct nonzero roots of $G$ gives

$$
 [Y^{d-1}]R_v=
   \begin{cases}
     (-1)^{v-d+1}B_{v-d+1},&v\ge d-1,\\
     (-1)^{m+1}B_{-v-1},&v<0.
   \end{cases}
$$

For the negative case the exact generating function is
$\sum_{j\ge1}[Y^{d-1}]R_{-j}z^{j-1}=-1/G(z)$.
The first inverse also satisfies
$R_{-1}(0)=\sum_{i=3}^s C_i>1$.
These identities do not use a bound on $|v|$.

If $0\le k<d$, then $R_k=Y^k$, which cannot have both positive
degree and constant term $\pm1$. If $k\ge d$ or $k<0$, its
degree is exactly $d-1=2s-5$. For $s\ge7$ this exceeds $s+1$.
At $s=6$ it equals $s+1$, but its leading coefficient has
absolute value greater than one except when $k=-1$. That last
case has constant term greater than one. Thus no such remainder,
even up to sign, is a monic polynomial of positive degree at most
$s+1$ and constant term $\pm1$.

This contradicts every possible $K$ and proves the assertion.
The $s=6$ boundary is included, and no lower bound on the power
$r$ beyond $r\ge2$ is used.

All statements here are ordinary exact algebra. They add no Lean
claim, source probability, numerical observation or complete
factoring bound. Under the weaker common-slot hypotheses this
proof alone does not exclude mixed repeated factors. For the actual
source their exclusion follows from the separate full-slot degree
argument, not from an extra conclusion about quadratic-order units.
Reducible squarefree completions and their component tests are not
excluded by either perfect-power or squarefreeness alone.
