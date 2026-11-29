# Negative roots in the prime-helper product family

This working note gives a uniform signature restriction for the explicit
$P=1$ family in [the simultaneous helper construction](cross-model-relation-acquisition.md#4-a-prime-indexed-specialization-of-the-existing-helper-interpolation).
It applies to every signed integer lift of the completion parameter.
It excludes a full-degree ambient signature certificate, while leaving
smaller components and the actual rank of the supplied unit group open.
All arguments here are ordinary; no Lean claim is made.

## 1. Statement

Let $N\ge5$, let $s\ge2$ be even, and let $C_1,\ldots,C_s\ge2$
be distinct integers coprime to $N$. Choose $h\ge1$ distinct positive
integers $\ell_j$ (prime labels are optional), and put

$$
 a_j=N\ell_j,\qquad
 H(Y)=\prod_{i=1}^s(Y^2+C_iY-1),\qquad
 G_t(Y)=Y(Y+t)H(Y)\prod_{j=1}^h(Y+a_j).
$$

For **every** integer $t$, the polynomial $F_t=1+G_t$ has at least
$s+h$ distinct negative real roots. If $t>0$ and
$t\notin\{C_1,\ldots,C_s,a_1,\ldots,a_h\}$, it has at least
$s+h+2$ distinct negative real roots.

The modular choice $t\equiv-1-H(1)^{-1}\pmod N$ is compatible with
the statement but is not needed in its proof. Neither the least
nonnegative representative nor a distribution on the other lifts is
assumed.

## 2. Every negative half-integer has product magnitude greater than one

Write $x=-a$, where $a=m+1/2$ and $m\ge0$ is an integer. Since $t$
is an integer,

$$
                         |x(x+t)|\ge a/2.
$$

The helper centers are integers at least $5$, separated by at least
$5$. Each distance $|a_j-a|$ is at least $1/2$, and at most one is
less than one. If one is less than one, all the others exceed one.
Consequently

$$
                         \prod_j|a_j-a|\ge1/2.
$$

For $a\ge7/2$, the two smallest possible absolute values of
$a^2-Ca-1$, as the integer $C\ge2$ varies, are
$a/2-1$ and $a/2+1$. Every other value has magnitude greater than
one. Distinctness of the $C_i$ and $s\ge2$ therefore give

$$
 |H(-a)|\ge a^2/4-1,\qquad
 |G_t(-a)|\ge\frac a4\left(\frac{a^2}4-1\right)
                 \ge\frac{231}{128}>1.
$$

For the three remaining values, the first two smallest factor
magnitudes give

$$
 |H(-1/2)|\ge63/16,\qquad
 |H(-3/2)|\ge91/16,\qquad
 |H(-5/2)|\ge9/16.
$$

Here every helper distance is at least $5-a>1$, so its entire
product is at least $5-a$. Combining this with $a/2$ proves
$|G_t(-a)|>1$ in all three cases too; the smallest resulting bound
is $225/128$ at $a=5/2$. Thus a negative value of
$G_t$ at any negative half-integer gives a strictly negative value
of $F_t$ there.

## 3. Count the actual sign-changing cells

The negative root $\mu_i$ of $Y^2+C_iY-1$ satisfies

$$
                         -C_i-1/2<\mu_i<-C_i.
$$

For every positive integer $m$, use the open cell
$I_m=(-m-1/2,-m+1/2)$. The $s+h$ negative roots of
$YH(Y)\prod_j(Y+a_j)$ lie in separate cells: the quadratic root
uses $I_{C_i}$, the helper root uses $I_{a_j}$, and
$C_i\ne a_j$ because $C_i$ is coprime to $N$. The root at zero
lies outside all these cells. There are no other negative roots.

A cell with exactly one root of $G_t$, counted with multiplicity,
has opposite signs of $G_t$ at its endpoints. At its negative
endpoint value, Section 2 gives $F_t<0$, whereas $F_t=1$ at the
root of $G_t$. The intermediate value theorem gives a root of
$F_t$ inside that cell. Different cells give distinct roots.

If $t\le0$, the added root $-t$ is not in a negative cell, so all
$s+h$ occupied cells give a root of $F_t$.

If $t>0$, its root lies in $I_t$. An unoccupied cell adds one
single-root cell, giving $s+h+1$ of them. An already occupied cell
instead has multiplicity two, leaving $s+h-1$ single-root cells.
This includes both a repeated helper root and the two distinct roots
when $t=C_i$.

Since $s$ is even, $H(-1/2)>0$. For $t>0$ this implies
$G_t(-1/2)<0$, and hence

$$
                         F_t(-1/2)<0<F_t(0)=1.
$$

There is one further root in $(-1/2,0)$, disjoint from all the
counted cells. This gives the two bounds in Section 1.

## 4. Exact rank consequence and its limits

If the full degree-$D=2s+h+2$ polynomial is irreducible, its field
has at least $s+h$ real embeddings and therefore unit rank at least

$$
                 \frac{D+s+h}{2}-1=\frac{3s}{2}+h.
$$

The supplied image-one helper candidates are the $h+1$ units
$\alpha,\alpha+a_1,\ldots,\alpha+a_h$. Even if their actual free
rank is the maximum $h+1$, the ambient sufficient certificate for
one seed-relation direction would require
$r_{\mathbb R}\le h$, which is impossible by Section 1.
Adding more prime helpers in this literal family does not repair
that full-degree signature certificate.

This conclusion is not a lower bound on the rank of the supplied
seed-and-helper group. An exact relation computation can still
succeed when the ambient sufficient inequality fails. The roots
counted above also need not all lie in one smaller irreducible
factor. Component extraction and component-specific helper ranks
must be assessed separately. No admission probability, factorization
lower bound, or exclusion of modified interpolation families follows
from the half-integer argument.
