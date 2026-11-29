# Integer ranges for paired translated helpers

For the interior natural complementary labels, the actual block
divisibilities force every paired translated-helper parameter to satisfy

$$
                              j>\ell/2,
                       \qquad \ell=\min_i C_i.
$$

In particular the formally degenerate candidates $j=0,-N$ and the
small translate $j=1$ cannot survive. This is an exact filter on the
[complete paired-helper menu](translated-completion-helper.md), not
a probability estimate or a proof that its remaining menu is empty.

## 1. The actual divisibility input

Use the repaired, wheel, or prime-filtered interleaved source with
$k\ge3$, $s=2k$, and positive coefficients $C_i\ge2$. Let
$F_t$ be the original monic constant-one completion, with the
modular-root condition $F_t(1)\equiv0\pmod N$. Assume an interior
natural complementary label, namely odd $1\le r\le s-1$,
allowing the exchanged label as well. One block has a common exponent
$e$ with

$$
                    1\le e\le k,
 \qquad H_B(Y):=\prod_{i\in B}(Y^2+C_iY-1)
                           \mid F_t(Y)-Y^{2e}
                           \quad\hbox{in }\mathbb Z[Y].
$$

The block has exactly $k$ factors. This is the acquired integral
block congruence, not a congruence only modulo $N$ or over a number
field. The endpoint with a zero low-block exponent is excluded from
this note's assertions.

At any integer $a$, evaluation gives

$$
                         H_B(a)\mid F_t(a)-a^{2e}.
$$

Consequently an integer value $F_t(a)=1$ requires an actual integer
divisor of $1-a^{2e}$. No factorization of that integer is needed
to use the inequalities below.

## 2. Positive arguments and small negative arguments

For every integer $a\ge2$, each coefficient $C_i\ge2$ gives

$$
                     a^2+C_i a-1>a^2.
$$

Thus $H_B(a)>a^{2k}\ge a^{2e}>a^{2e}-1>0$. If
$F_t(a)=1$, the positive integer $H_B(a)$ would divide the smaller
positive integer $a^{2e}-1$, a contradiction. Hence

$$
                        F_t(a)\ne1\qquad(a\ge2).
$$

Also $F_t(1)\ne1$, since $N>1$ and $F_t(1)$ is zero
modulo $N$.

Now take an integer $a\ge2$ with $2a\le\ell$, where
$\ell=\min_i C_i$. Every factor at $-a$ is negative and has
absolute value

$$
             |a^2-C_i a-1|=C_i a+1-a^2\ge a^2+1>a^2.
$$

It follows that $|H_B(-a)|>a^{2k}\ge a^{2e}$. The same
integer-divisor comparison excludes $F_t(-a)=1$. Therefore

$$
                  F_t(-a)\ne1
                        \qquad(2\le a,\ 2a\le\ell).
$$

The arguments $a=0$ and $a=1$ in this negative-argument assertion
are deliberately omitted. At $0$ the value is one by normalization;
at $-1$ the required residue $(-1)^{2e}$ is also one, so the
divisor comparison has a zero right side and does not apply.

## 3. Consequence for shifts exactly one modulus apart

Suppose integers $j,t$ satisfy the paired equations

$$
                         F_t(-j)=F_t(-j-N)=1.
$$

If $j<0$, the first argument $-j$ is a positive integer, already
excluded by Section 2. Thus $j\ge0$.

The actual ruler gives the stronger elementary size guard

$$
                         \ell>2(N+1).
$$

Indeed $\ell=M+aQw_1'$ and
$w_1'=r_1'+8N(k+1)$ with $M,a,Q,r_1'>0$; the unfiltered
case has $Q=1$. This bound holds for every positive successful
multiplier and every positive CRT translation, regardless of the
choice of wheel or repair procedure.

If $j=0$, the second argument is $-N$, with $N\ge2$ and
$2N<\ell$, contradicting the small-negative-argument exclusion.
If $j=1$, use $a=N+1$ in the same way. Finally, if $j\ge2$
and $2j\le\ell$, the first argument is already excluded. These
cases prove the claimed strict restriction $2j>\ell$.

This does not extend automatically to the endpoint with $e=0$:
then $1-a^{2e}=0$, so the decisive positive-divisor comparison
vanishes. Nor does it concern ratios of translated elements that
are units even though their individual full norms are not one.

## 4. A further exact integer divisor filter

The range restriction makes $j$ and $j+N$ nonzero. Since
$F_t(0)=F_t(-j)=F_t(-j-N)=1$, monic polynomial division at
these three distinct integer roots gives an integer polynomial $R_t$
with

$$
             F_t(Y)-1=Y(Y+j)(Y+j+N)R_t(Y).
$$

One can obtain this by dividing off the factors successively. After
dividing one factor, its nonzero value at either remaining root
allows cancellation in $\mathbb Z$; division by a monic linear
polynomial retains integer coefficients. Comparing the linear term
gives

$$
                             j(j+N)\mid F_t'(0).
$$

For the interior normalization used here,

$$
 F_t=Y(Y+t)H+P_e,\qquad
 H(0)=1,\quad P_e'(0)=-\sum_i C_i.
$$

The last identity follows from
$P_e=H+Y^{s+1}(Y^r+R_r(Y^{-1}-Y))$: its second summand
has no linear term because $\deg R_r\le s-1$ and
$r\le s-1$. The exchanged representative has the same property.
Thus every surviving paired candidate also satisfies

$$
                            j(j+N)\mid t-\sum_i C_i.
$$

This is a directly computable filter once the finite eliminant has
supplied $j,t$. It does not assert that the right side is small,
nonzero, or easy to factor. The polynomial root acquisition remains
the way to acquire the menu; the divisor condition is not an
unbounded integer-divisor enumeration.

All filters use public coefficients and integer parameters only.
They preserve the conditional private-root law on retained models.
They prove no frequency estimate for retained models, no helper
independence, and no field-signature or factoring bound.

The [checked finite core](paired-helper-integer-range-formalization.md)
derives the actual quadratic and product inequalities, integer
nondivisibility, and evaluated-polynomial exclusions in Sections 1–2.
The source bounds, complete paired-parameter range argument, and
three-root divisor filter remain ordinary proofs.
