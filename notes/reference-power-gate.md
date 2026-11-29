# Two reference powers remove derivative rejection

The controlled source can always return either a proper factor or a
field in which the public root has invertible derivative. It suffices
to choose the reference exponent from $\{2,4\}$ before constructing
the field. This adds at most two to its degree and preserves the
integral units, the complete real-sign kernel, the dyadic pair squares
and all original private-root fibers.

The [Lean companion](reference-power-gate-formalization.md) checks the
literal unit certificates, formal derivative shift and integer gcd
branch. The field, local, distribution and complexity arguments below
are ordinary proofs.

The theorem concerns acquisition and legal specialization. The actual
global squareclass rank is measured in the selected field; its law is
not assumed to equal the law for either fixed exponent.

## 1. Public construction and the derivative identity

Let $N=pq$ be a product of distinct odd primes, let $s=2k+1\ge3$,
and use the [controlled lifts](adjacent-seed-square-candidates.md):
independent unit seeds $x_i$, exposed images $R_i=x_i^2\bmod N$,
and positive multiples of four

$$
 C_i\equiv R_i\pmod N,\qquad
 4N(i-1)+4\le C_i\le4Ni-4.
$$

Write $P=\prod_iR_i$ and choose the same odd $0<t<2N$ with
$t\equiv-1-2P^{-1}\pmod N$. Set

$$
 q_i(Y)=Y^2+C_iY-1,\quad H=\prod_iq_i,\quad
 L=Y+N,\quad G=Y+t,\quad F_r=2+L^{2r}HG
 \quad(r=1,2).
$$

Both $F_r(1)$ vanish modulo $N$. In the ring $\mathbb Z/N\mathbb Z$,
$L(1)=L'(1)=1$, $H(1)=P$, $G(1)=-2P^{-1}$ and
$H'(1)/H(1)=s+2\sum_iR_i^{-1}$. Consequently

$$
 D_r:=F_r'(1)
     =P-2s-4r-4\sum_iR_i^{-1},
 \qquad D_2=D_1-4.
$$

Choose integer representatives and compute $g=\gcd(D_1,N)$.

1. If $1<g<N$, return the proper divisor.
2. If $g=1$, choose $r=1$.
3. If $g=N$, choose $r=2$. Then $D_2\equiv-4\pmod N$ and
   $\gcd(D_2,N)=1$, because $N$ is odd.

Thus every field-producing branch has a unit derivative. No trial is
rejected by this gate. The calculation uses only public square images
and can be performed before expanding either defining polynomial.

## 2. Field and integral-unit certificates

The polynomial $F_r(X-N)$ is monic of degree
$d_r=2s+2r+1$, reduces to $X^{d_r}$ modulo two, and has constant
term exactly two. It is Eisenstein at two. Let
$K_r=\mathbb Q(\alpha)$, $F_r(\alpha)=0$, and $\pi=\alpha+N$.

For each seed put

$$
 B_i=\frac{q_i-L^2}{2}\in\mathbb Z[Y],
 \qquad A_{i,r}=L^{2r-2}(H/q_i)G.
$$

The division by two is integral because $C_i$ is even and $N$ is odd;
$H/q_i$ denotes the explicit product of the other seed factors.
The following identity is literal in $\mathbb Z[Y]$:

$$
 (1-B_iq_iA_{i,r})(1+B_iL^2A_{i,r})
       =1-B_i^2A_{i,r}F_r.
$$

Also $q_i=L^2+2B_i$ and $F_r=2+L^2q_iA_{i,r}$. Evaluating at
$\alpha$ therefore gives the actual order units

$$
 U_i=1-B_i(\alpha)q_i(\alpha)A_{i,r}(\alpha)
     =\frac{q_i(\alpha)}{\pi^2},\qquad
 U_i^{-1}=1+B_i(\alpha)\pi^2A_{i,r}(\alpha).
$$

Here $\pi\ne0$ since $F_r(-N)=2$. Under the public order map
$\alpha\mapsto1\bmod N$, the image of $U_i$ is still $R_i$.
Every construction and the choice of $r$ depends only on the exposed
images. Conditioning on those choices leaves the original independent
four-element square-root fibers intact.

## 3. The candidate span survives both choices

The real-sign proof for each designated pair
$U_{2j}U_{2j+1}$ uses only that the reference power is even.
Where the two quadratic factors have opposite signs, the original
coefficient ordering and $C_2>t$ give $HG>0$. Hence $F_r\ge2$
there for either $r$. The pair is positive at every real embedding.

The exact real-sign kernel also remains the span of these pairs.
The negative-embedding proof in the
[adjacent-pair note](adjacent-seed-square-candidates.md) uses sign
changes between $-C_i-1/2$ and $-C_i$. Passing from $r=1$ to $r=2$
multiplies the nonconstant term by $L^2$. At $-C_i$ this factor is
at least one. At $-C_i-1/2$, it is at least $1/4$ when
$C_i\ge N-1$, leaving the old magnitude bound greater than
$6\cdot48/32=9>2$; when $C_i\le N-3$, the factor is at least
$25/4$. Thus the same endpoint sign changes persist. Finally
$F_r(0)=2-N^{2r}t<0$, while its value at every quadratic root is two.
The same positive embedding and negative suffix sign rows give
$e_1=0$ and $e_{2j}=e_{2j+1}$.

At the unique dyadic completion, normalize $v(\pi)=1$, so
$v(2)=d_r$. The equation

$$
 \pi^2\bigl(\pi^{2r-2}H(\alpha)G(\alpha)\bigr)=-2
$$

shows that the parenthesized element has valuation $d_r-2$.
For every even $C$ the same integral defect identity gives
$v(q_C(\alpha)/\pi^2-1)\ge d_r-2$.
The [period-four proof](dyadic-quadratic-squareclasses.md) now applies
with $d=d_r$: its error has valuation at least $3d_r-4>2d_r$.
Thus every designated pair, and its entire binary span, is a local
square at two for both choices of $r$.

No global square follows merely from these local properties.

## 4. One square query, with a legal root readout on every field

For the selected field put $A_j=U_{2j}U_{2j+1}$ and let $c_*$
be the rank of their images in $K_r^\times/K_r^{\times2}$.
Draw a uniform nonzero $b\in\mathbb F_2^k$ and test $A^b$ by
factorization of $Z^2-A^b$ over the explicitly supplied field.
The exact probability of a square, conditional on the public field, is

$$
                         f_k(c_*)=\frac{2^{k-c_*}-1}{2^k-1}.
$$

If the test returns $\beta^2=A^b$, the
[global-square reader](canonical-global-square-readout.md) gives
$F_r'(\alpha)\beta=B(\alpha)$ with an integral polynomial
$B$ of degree less than $d_r$. Its public value
$B(1)/F_r'(1)\bmod N$ is now always defined. Comparison with the
saved original root product has conditional factor probability one
half. The disjoint seed pairs make every nonzero $b$ a nonzero
original seed parity.

Only one field and one square query are acquired per complete trial.
When no factor is returned, restart with fresh seeds and coins.
The algorithm does not wait inside a field with $c_*=k$.

## 5. Complete cost and comparison with the preceding trial

For fixed $N$, let $\rho_{\mathrm{fac}}$ be the probability of a
proper-factor exit before field acquisition, and define

$$
 \theta_*=\mathbb E\left[
       \mathbf1_{\text{a field was acquired}}\,f_k(c_*)\right].
$$

The integrand is zero on earlier factor exits. If the complete mean
trial cost is $\mu_*$, fresh restarts give

$$
 \mathbb E T_N
   \le\frac{\mu_*}{\rho_{\mathrm{fac}}+\theta_*/2}
   \le\frac{2\mu_*}{\theta_*}
 \qquad(\theta_*>0).
$$

No cost/success independence is needed. Source acquisition has its
existing polynomial expected cost; all public arithmetic, expanded
polynomials, query products, number-field factorizations and legal
readouts have polynomial bit cost in $n,s$. Replacing $d_1$ by
$d_1+2$ preserves this bound. These charges include failed square
queries and all preceding source work.

There is also an exact comparison on the same raw source law.
Let $c_r$ denote the rank in the fixed-exponent field whenever the
source reached this stage. Then

$$
 \theta_*
   =\mathbb E\left[
      \mathbf1_{g=1}f_k(c_1)+\mathbf1_{g=N}f_k(c_2)\right]
   \ge
     \mathbb E\left[\mathbf1_{g=1}f_k(c_1)\right]
   =\theta_{\mathrm{old}}.
$$

Use zero terms on source factor exits. The retained $r=1$ branch is
literally the preceding trial; the formerly rejected branch now has a
legal query. This comparison makes no assertion that $c_1=c_2$ or
that the two ranks have the same distribution.

The next quantitative target concerns the global rank under this
explicit two-choice field law. A probability at least $\rho$ of
acquiring a field with $c_*\le C<k$ gives
$\theta_*\ge\rho\,2^{-C-1}$ and expected work at most
$2^{C+2}\mu_*/\rho$. There is no additional derivative condition on
that event. Polynomial $\mu_*$ and
$C+\log_2(1/\rho)\le g(n)\log_2n+O(\log n)$ would give
$n^{g(n)+O(1)}$ expected work.
