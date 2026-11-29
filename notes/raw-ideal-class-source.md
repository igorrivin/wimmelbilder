# A raw source for every imaginary quadratic ideal class

This note acquires a class source without normalizing by the class number.
Let $N=pq$ with distinct odd primes, let $c$ be a known factored squarefree
integer coprime to $N$, and let $D<0$ be a fundamental discriminant of
the form $-cN$ or $-4cN$. Write $\Delta=|D|\ge15$ and
$\mathcal C=\mathrm{Cl}(D)$. Even inputs and prime squares are
handled before this setting. All costs below are polynomial in
$\log\Delta$ per raw proposal; a proposal may fail.

Choose the public power of two

$$
 Q=2^s,\qquad (100\Delta)^{20}\le Q<2(100\Delta)^{20}.
$$

The construction gives every primitive integral ideal of norm in
$[Q,2Q)$ coprime to $D$ the same raw probability
$1/(2Q(s+1))$. Every ideal class consequently has raw probability at
least

$$
 \frac{1}{2\sqrt\Delta\,(s+1)(1+\log\Delta)},
$$

and the largest and smallest class probabilities have ratio at most two.
Neither the class number nor a class-group generating set is an input.
The proof is ordinary mathematics; no executable implementation or Lean
complexity theorem is asserted here.

## 1. Factored norms and indexed ideal roots

Choose $j$ uniformly from $\{0,\ldots,s\}$, put $U=2^j$, and generate
a uniform factored $d\in[U,2U)$. Given $d$, use fresh randomness to
generate a uniform factored $e\in[1,E]$, where
$E=\lfloor(2Q-1)/d\rfloor$. The first draw can be
made by drawing a uniform factored integer at most $2U-1$ and rejecting
values below $U$; its expected number of draws is less than two.
Reject unless $q_0=de\ge Q$ and $\gcd(d,e)=1$, and then accept this
ordered pair with probability $UE/(2Q)\le1$.
Each particular coprime ordered pair with $Q\le de<2Q$ has raw
probability exactly $1/(2Q(s+1))$. A given $q_0$ has exactly
$2^{\omega(q_0)}$ such pairs.

Reject if $\gcd(q_0,D)>1$. From the known factorization, test splitting
and construct the roots

$$
 b\pmod {2q_0},\qquad b^2\equiv D\pmod {4q_0}.
$$

There are exactly $2^{\omega(q_0)}$ roots if every prime factor of
$q_0$ splits, and none otherwise. This includes even norms: for odd
$D$, the factor $2$ splits precisely when $D\equiv1\pmod8$, giving
two root classes for every positive power of $2$; $D\equiv5\pmod8$
gives none. If $D$ is even, the coprimality test already excludes even
$q_0$. Choose the root by independent local sign indices, without
enumerating the full root set. The resulting ideal is

$$
 I=(q_0,(-b+\sqrt D)/2).
$$

These are exactly the primitive integral ideals of norm $q_0$.
The root-slot probability cancels $2^{\omega(q_0)}$, proving the stated
equal raw ideal mass. Primality tests, roots modulo known primes,
Hensel lifting, CRT, rational coins and all integer encodings have
expected polynomial bit cost. Kalai's exact factored-integer source is
the only random-integer acquisition input; see the
[primary algorithm](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/2003-Generating_Random_Factored_Numbers_Easily-SODA.pdf).
The procedure does not repeat until an ideal is produced: failures are
retained as raw failures in subsequent work accounting.

## 2. A uniform elementary count in every class

Fix a primitive integral ideal $A$ in the inverse of the desired class,
using the basis $(a,(-b+\sqrt D)/2)$ associated with a reduced form
$f(X,Y)=aX^2+bXY+c_0Y^2$. Every integral ideal in the desired class is
uniquely

$$
 J=(\alpha)A^{-1},\qquad \alpha\in A\setminus\{0\},
$$

modulo multiplication of $\alpha$ by a unit. Its norm is $f(x,-y)$
when $\alpha=ax+(-b+\sqrt D)y/2$. Moreover $J\subseteq m\mathcal O_D$
if and only if $\alpha\in mA$, which is equivalent to $m\mid x,y$.
Thus primitive ideals correspond exactly to primitive integer vectors.
There are two units because $\Delta\ge15$.

Reduction gives $|b|\le a\le c_0$ and hence
$f(x,y)\ge(x^2+y^2)/2$. The ellipse $f<X$ has area
$2\pi X/\sqrt\Delta$ and perimeter at most $2\pi\sqrt{2X}$.
For a translate of the lattice $M\mathbb Z^2$, the number of points
in $Q\le f<2Q$ differs from its area divided by $M^2$ by at most

$$
 44\sqrt Q/M+8.
$$

For completeness, attach a unit square to each point after scaling by
$1/M$. The discrepancy is contained in the distance-one neighborhood
of the ellipse boundary. Its area is at most twice the perimeter plus
$\pi$; apply this to both ellipses. This argument also covers the
half-open boundary convention.

Put $M=\mathrm{rad}(\Delta)$. For each odd prime $\ell\mid D$,
the primitive form modulo $\ell$ is a nonzero scalar times a linear
form squared, so exactly $\ell$ of the $\ell^2$ vectors have norm
zero. At $2\mid D$, $b$ is even and at least one of $a,c_0$ is odd;
the norm modulo two is a nonzero linear function, with the same count.
CRT therefore gives exactly
$M^2\prod_{\ell\mid D}(1-1/\ell)$ norm-coprime residue classes.

Use the identity $[\gcd(x,y)=1]=\sum_{m\mid x,y}\mu(m)$.
Only $m\le2\sqrt Q$ and $\gcd(m,M)=1$ can contribute. Applying the
translated-lattice estimate after division by $m$, and summing its
error, gives a primitive-vector count

$$
 \frac{2\pi Q}{\sqrt\Delta}\,\delta_D+E_D(Q),\qquad
 \delta_D=\frac6{\pi^2}\prod_{\ell\mid D}\frac\ell{\ell+1},
 \qquad
 |E_D(Q)|\le100\Delta^2\sqrt Q(1+\log Q).
$$

Indeed the error before this simplification is at most
$44M\sqrt Q(1+\log(2\sqrt Q))+16M^2\sqrt Q+7\sqrt Q/\sqrt\Delta$.
The last term bounds the tail of the absolutely convergent Möbius
series. No factorization of $D$ is needed by the algorithm; its prime
divisors are used only in this counting proof.

The density has an elementary uniform lower bound:

$$
 \prod_{\ell\mid D}(1+1/\ell)
 =\sum_{d\mid M}1/d\le1+\log\Delta,
 \qquad
 \delta_D\ge\frac6{\pi^2(1+\log\Delta)}.
$$

Our explicit $Q$ makes the displayed error at most one third of the
main term. For example, $1+\log Q\le100\Delta$,
$1+\log\Delta\le\Delta$, and $\sqrt Q\ge(100\Delta)^{10}$ already
imply this for every $\Delta\ge15$. Dividing by the two units gives
the ideal count in each class. Multiplying by the raw ideal mass from
Section 1 proves both the lower raw class mass and the ratio-two
claim. This uses neither an estimate for $L(1,\chi_D)$ nor a class
number normalization.

## 3. Squaring and an actual factor from a dependency

Reduce the sampled class canonically, square it, and canonically reduce
again. These class-group operations have polynomial bit cost. If the
square form has a smooth leading coefficient coprime to $D$, its prime
ideal factorization gives a signed relation

$$
 [I_i]^2=\prod_{\ell\in\mathcal F}[\mathfrak p_\ell]^{e_{i\ell}}.
$$

Choose all orientations and the signed exponent readout canonically
from the reduced square form. Conditional on that square, the source
class ranges over its entire $\mathcal C[2]$-coset with probability
ratio at most two. A fresh block of accepted rows retains independence
under this conditioning. Smoothness tests and dependency selection may
use the square forms and exponents, but not their sampled square-root
classes, norm metadata or proposal durations.

For a nonzero binary dependency $v$, set

$$
 J=\prod_i[I_i]^{v_i}
   \prod_{\ell\in\mathcal F}
      [\mathfrak p_\ell]^{-\frac12\sum_i v_i e_{i\ell}}.
$$

Then $J^2=1$. Choose any index with $v_i=1$ and condition on all other
source classes. Varying that one class makes $J$ range over all of
$\mathcal C[2]$ with the same ratio-two law.

For the concrete readout, a reduced ambiguous form $(a,b,c_0)$ has
$b=0$, $b=a$, or $a=c_0$. Respectively,

$$
 D=-4ac_0,\qquad D=a(a-4c_0),\qquad D=(b-2a)(b+2a).
$$

Remove powers of two and take absolute values. The resulting factors
are coprime and multiply to the odd part of $D$. The map from
$\mathcal C[2]$ onto these unordered coprime factorizations is
surjective with equal fiber sizes, including all fundamental
discriminant two-parts. These precise statements and the polynomial
composition/reduction algorithms are given in
[Lenstra–Pomerance, Section 2.4 and Theorem 2.5, pp. 487–488](https://math.dartmouth.edu/~carlp/PDF/paper85.pdf).
Exactly half of the factorizations put $p$ and $q$ on different sides.
Taking a gcd with $N$ then returns a proper factor. The ratio-two law
therefore gives success at least $1/3$ for a fresh dependency block.
Known factors of $c$ and the two-part do not change this half count.

Finally let $g=|\mathcal C[2]|=|\mathcal C/\mathcal C^2|$. If a
separate construction supplies $S$ distinct smooth square classes,
their total raw preimage mass is at least
$gS/(2\sqrt\Delta(s+1)(1+\log\Delta))$. In particular a
same-genus pairing count $S\ge M_0^2/(g2^J)$ cancels $g$ exactly.
The split-prime supply, its multiplier cost, the number of smooth
classes, relation collection and linear algebra must still be paid
in the complete factoring algorithm. This note acquires the source
and verifies its factor-readout law; it does not assume those other
costs away.
