# No perfect-square completion in the growing two-supported family

For the [two-supported source](two-supported-exponent-source.md),
no completion is a perfect square when $s\ge6$. The common shift
may be any integer, and both exceptional exponents may be arbitrary.
Thus the polynomial cap on those exponents is immaterial to this
particular exclusion.

The conclusion concerns perfect squares of the whole polynomial.
It does not exclude other repeated-factor parameters, nonnegative
completions that are not squares, or eligible irreducible components.
The [critical-component search](critical-component-completion.md)
therefore remains a genuine finite extension of the nonnegative search.

## 1. Only the common slots and their separation are needed

Let $s\ge6$ and suppose $F\in\mathbb Z[Y]$ is monic of degree
$2s+2$, with $F(0)=1$. For the common slots $i=3,\ldots,s$,
let $C_i\ge2$ be distinct integers satisfying

$$
                     |C_i-C_j|>2\qquad(i\ne j).
$$

Assume, for an arbitrary integer $b$,

$$
             F(y_i)=y_i^{2b},\qquad y_i^2+C_i y_i-1=0.
$$

The inverse $y_i^{-1}=y_i+C_i$ makes negative powers integral.
These are precisely the common-slot equations of every completion
in the two-supported family. Its common-slot differences are
$a(w_i-w_j)$, whose absolute values are at least $a(N+1)>2$.
No equation from either exceptional slot, no modular condition,
and no signature assumption is used below.

Suppose for contradiction that $F=K^2$. Choosing the sign of the
square root gives a monic $K\in\mathbb Z[Y]$ of degree $s+1$,
with $K(0)=\pm1$. The same conclusion holds if one initially
assumes a square over $\mathbb Q$: a monic rational factor of a
monic integer polynomial is integral.

Each $k_i=Y^2+C_iY-1$ is irreducible over $\mathbb Q$, since
$C_i^2+4$ lies strictly between $C_i^2$ and $(C_i+1)^2$ for
$C_i\ge2$. Hence in its field,

$$
                         K(y_i)=\epsilon_i y_i^b,
                         \qquad \epsilon_i\in\{1,-1\}.
$$

## 2. The actual pair quotient forces one common sign

For two distinct common slots, put $\Delta=C_j-C_i$. Their
integer quotient ring is

$$
 \mathbb Z[Y]/(k_i,k_j)
       \simeq (\mathbb Z/\Delta\mathbb Z)[Y]/(k_i).
$$

Indeed $k_j-k_i=\Delta Y$, and $Y$ is a unit modulo $k_i$,
with inverse $Y+C_i$. The monic quadratic on the right makes it
a free module with basis $1,Y$ over $\mathbb Z/\Delta\mathbb Z$.

The two equations for $K$ descend to this same quotient. If their
signs were opposite, they would give $2Y^b=0$. Invertibility of
$Y^b$ would then give $2=0$, which in the displayed free module
means $\Delta\mid2$. This contradicts $|\Delta|>2$.
All common signs therefore equal one sign $\epsilon$.

Put

$$
 m=s-2,\qquad d=2m,
 \qquad G(Y)=\prod_{i=3}^s(Y^2+C_iY-1).
$$

Its constant term is $(-1)^m$, so $Y$ is an integral unit modulo
$G$. Let $R_b$ denote the unique integer remainder of $Y^b$
modulo $G$, of degree below $d$, for every integer $b$.
The common-sign equations imply $K\equiv\epsilon R_b\pmod G$.
As $s+1<d$ for $s\ge6$, both sides already have degree below
$d$, and therefore

$$
                              K=\epsilon R_b.
$$

We now show that none of these remainders can have both the required
degree, leading coefficient and constant term.

## 3. Exact leading coefficients for positive and negative powers

Define the integer coefficients $B_j$ by

$$
 \prod_{i=3}^s(1-C_i z-z^2)^{-1}
                   =\sum_{j\ge0}B_jz^j.
$$

They satisfy $B_0=1$ and $B_j>1$ for every $j\ge1$.
Every factor has nonnegative coefficients, and selecting only
repeated linear terms from one factor already contributes
$C_i^j\ge2$ to $B_j$.

For completeness, the leading coefficient of the remainder of
$Y^v$ modulo $G$, for any integer $v$, is

$$
                  \sum_{G(\alpha)=0}\frac{\alpha^v}{G'(\alpha)}.
$$

This is the coefficient of $Y^{d-1}$ in literal Lagrange
interpolation at the distinct, nonzero roots of $G$. For
$v\ge d-1$, the generating function for these coefficients is
$z^{d-1}/\prod_\alpha(1-\alpha z)$. Since

$$
 \prod_\alpha(1-\alpha z)
       =\prod_{i=3}^s(1+C_i z-z^2),
$$

it follows that

$$
 [Y^{d-1}]R_v=(-1)^{v-d+1}B_{v-d+1}\qquad(v\ge d-1).
$$

For negative powers, partial fractions give the exact different
generating function

$$
 \begin{split}
 \sum_{k\ge1}[Y^{d-1}]R_{-k}\,z^{k-1}
   &=\sum_{G(\alpha)=0}\frac{1}{G'(\alpha)(\alpha-z)}\\
   &=-\frac1{G(z)}
    =(-1)^{m+1}\sum_{j\ge0}B_jz^j.
 \end{split}
$$

Consequently

$$
                  [Y^{d-1}]R_{-k}=(-1)^{m+1}B_{k-1}
                  \qquad(k\ge1).
$$

All of these coefficients are nonzero. The exceptional first
inverse also has the explicit constant term

$$
                           R_{-1}(0)=\sum_{i=3}^s C_i.
$$

To see this, write $G(Y)=Y^d+\cdots+g_1Y+g_0$. Monic division
gives $R_{-1}=-(Y^{d-1}+\cdots+g_1)/g_0$, while
$g_0=(-1)^m$ and $g_1=(-1)^{m-1}\sum_i C_i$.

## 4. The degree and constant-term contradiction

If $0\le b<d$, then $R_b=Y^b$. No monomial can simultaneously
have degree $s+1\ge7$ and constant term $\pm1$.

If $b\ge d$, then $R_b$ has degree $d-1$ and leading
coefficient of absolute value $B_{b-d+1}>1$. For $s\ge7$
its degree already exceeds $s+1$; for $s=6$ its degree equals
$s+1$, but its leading coefficient cannot be that of $K$.

If $b=-k<0$, the remainder again has degree $d-1$. This
exceeds $s+1$ when $s\ge7$. At $s=6$, every $k\ge2$ has
leading coefficient of absolute value $B_{k-1}>1$. The last
case, $s=6,k=1$, has constant term of absolute value
$\sum_i C_i>1$. It also cannot equal $K$ up to sign.

Every integer common shift has been covered. Thus $F$ is never
a perfect square under the stated hypotheses. This is an ordinary
exact algebraic obstruction, independent of the source probabilities
and numerical exponent cap. It adds no Lean or experimental claim.

The [quadratic-order unit argument](two-supported-perfect-power-obstruction.md)
extends these common-slot hypotheses to exclusion of all proper perfect
powers. For the actual source, the independent
[full-slot degree bound](two-supported-component-degree.md) combines
with the square case already proved here to exclude every repeated
factor. Its remaining completion search concerns squarefree factors.
