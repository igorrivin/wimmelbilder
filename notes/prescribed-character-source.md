# A square source with prescribed finite characters

For any supplied binary matrix, polynomial work acquires a modified
coefficient-lift source whose adjacent pair units have exactly those
character rows at explicitly acquired simple residue roots. The public
square images, the canonical completion parameter and every private
root fiber are preserved. The construction retains the acquired field,
integral units, real positivity, dyadic squares and legal modular
readout of the [two-reference source](reference-power-gate.md).

A matrix of rank $k-1$ with kernel $\langle b_0\rangle$ leaves exactly
one possible nonzero global-square parity. One global square test then
decides whether the actual kernel is nonzero. This changes the source
law: its useful-square frequency is not inherited from the earlier
coefficient lifts. A full-rank prescribed matrix instead forces that
kernel to be zero.

The [Lean companion](prescribed-character-source-formalization.md)
checks the literal pair rescaling, its full derivative quadratic,
the two-bad-choice bound and acquisition from a larger finite pool.
The prime and CRT constructions, source laws, global kernel and
all probability and cost statements below are ordinary mathematics.

## 1. Input and the public completion choice

Let $N=pq$ be a product of distinct odd primes. Trial division by three
either returns a factor or leaves $p,q\ge5$. Put
$n=\lceil\log_2(N+1)\rceil$, $s=2k+1\ge3$, and acquire independent
uniform unit seeds $x_1,\ldots,x_s$ with public images
$R_i=x_i^2\bmod N$. Unit acquisition uses gcd tests; proper divisors
are returned, and zero residues are discarded with their work charged.

For every fixed tuple of unit images, the private roots are uniform
and independent on the four-element fibers of the squaring map.
All subsequent choices in this note use only the public images.

Write $P=\prod_iR_i$. Choose the unique odd $0<t<2N$ with

$$
                         t\equiv-1-2P^{-1}\pmod N.
$$

The [reference-power gate](reference-power-gate.md) uses

$$
 D_1=P-2s-4-4\sum_iR_i^{-1},\qquad D_2=D_1-4\pmod N.
$$

If $\gcd(D_1,N)$ is proper, return it. If it is one, set $r=1$;
if it is $N$, set $r=2$. In the last case $D_2\equiv-4\pmod N$
is a unit. For any coefficient lifts $C_i\equiv R_i\pmod N$,
the resulting polynomial

$$
 q_i(Y)=Y^2+C_iY-1,\quad L=Y+N,\quad H=\prod_iq_i,\qquad
 F(Y)=2+L(Y)^{2r}H(Y)(Y+t)
$$

therefore satisfies $F(1)\equiv0\pmod N$ and
$\gcd(F'(1),N)=1$.

Supply a binary matrix $M\in\mathbb F_2^{a\times k}$. It may be a
public function of the images, with its entire acquisition charged.
The task is to realize its rows as quadratic characters of

$$
 A_j=\frac{q_{2j}(\alpha)q_{2j+1}(\alpha)}
                 {(\alpha+N)^4},\qquad 1\le j\le k,
 \qquad F(\alpha)=0.
$$

No root of an auxiliary public value modulo $N$ is requested.

## 2. Polynomial acquisition of suitable auxiliary primes

For $a=0$ this section is unnecessary. Otherwise set

$$
                V=2N(N+1)(t+1),\qquad J=a+3n+10.
$$

Since $0<t<2N$, we have $V<8N^3<2^{3n+3}$, so fewer than
$3n+3$ distinct primes divide $V$. Among the first $J$ primes,
after discarding $2,3,5,7$ and all divisors of $V$, at least $a$
remain.

These primes can be acquired deterministically at polynomial cost
using an elementary prime-count bound. For every positive integer
$m$, the largest coefficient of $(1+X)^{2m}$ gives

$$
                   \binom{2m}{m}\ge\frac{4^m}{2m+1}.
$$

For each prime $p\le2m$, the factorial valuation formula shows that
$v_p\binom{2m}{m}\le\lfloor\log_p(2m)\rfloor$: each summand
$\lfloor2m/p^j\rfloor-2\lfloor m/p^j\rfloor$ is zero or one.
Consequently

$$
 \binom{2m}{m}\le(2m)^{\pi(2m)},\qquad
 \pi(2m)\ge
       \frac{2m-\log_2(2m+1)}{\log_2(2m)}.
$$

Take $m=J^2$. For $J\ge8$, the elementary inequality
$2J^2\le2^J$ follows by induction from $J=8$.
Thus $\log_2(2J^2)\le J$ and
$\log_2(2J^2+1)\le J+1\le J^2$, giving $\pi(2J^2)\ge J$.
Sieve through $2J^2$ and keep the first $J$ primes. No prime
number theorem or distribution hypothesis for quadratic characters
is needed.

For each candidate prime $\ell$, first compute $\gcd(\ell,N)$
and return a proper divisor when found. Otherwise test divisibility
of $(N+1)(t+1)$ and discard a prime that divides it. The retained
distinct primes $\ell_1,\ldots,\ell_a$ satisfy

$$
               11\le\ell_\nu\le2J^2,\qquad
               \gcd(\ell_\nu,2N(N+1)(t+1))=1.
$$

There is no factorization of $V$. The sieve has polynomial numerical
range in $n+a$, and all gcd work, including proper-factor exits, is
part of the complete proposal.

An explicitly supplied verified prime menu is another valid input,
provided it contains enough primes satisfying these tests; the
numerical scans used below must then be charged in the sizes of
those primes. The stated polynomial bound uses the acquired menu
$\ell_\nu\le2J^2$.

## 3. Realize one row at a simple residue root

Fix one retained prime $\ell$ and a desired row
$b=(b_1,\ldots,b_k)$. All calculations in this section are in
$\mathbb F_\ell$. Scan $1,\ldots,\ell-1$ and use Euler's criterion
to acquire a nonsquare $\nu$. Put

$$
 \lambda_j=\nu^{b_j},\qquad
 P_\ell=-\frac{2}{(N+1)^{2r}(t+1)}.
$$

Initially choose

$$
 c_{2j}=1,\qquad c_{2j+1}=\lambda_j,\qquad
 c_1=\frac{P_\ell}{\prod_j\lambda_j}.
$$

All $c_i$ are nonzero. The coefficient choices $C_i\equiv c_i\pmod\ell$
make $q_i(1)=c_i$, so they force

$$
 F(1)=0,\qquad
 \left(c_{2j}c_{2j+1}\right)^{(\ell-1)/2}=(-1)^{b_j}.
$$

We also force $F'(1)\ne0$ while preserving every pair product.
Hold all coefficients outside the first pair fixed, and set

$$
 R(Y)=(Y+N)^{2r}(Y+t)\prod_{i\notin\{2,3\}}
                  (Y^2+c_iY-1).
$$

Write $a_0=c_2=1$ and $b_0'=c_3=\lambda_1$. For $z\ne0$ replace
these two coefficients by $za_0,z^{-1}b_0'$, and let

$$
               F_z(Y)=2+R(Y)q_{za_0}(Y)q_{z^{-1}b_0'}(Y).
$$

The literal derivative identity is

$$
 zF_z'(1)=
 2R(1)a_0z^2+
 a_0b_0'\bigl(R'(1)+2R(1)\bigr)z+
 2R(1)b_0'.
$$

Indeed, $q_c(1)=c$ and $q_c'(1)=c+2$. The product at one
is always $a_0b_0'$, while the derivative of the two-factor
product is
$2a_0b_0'+2za_0+2z^{-1}b_0'$.

The displayed quadratic has nonzero leading coefficient:
$\ell$ is odd and $R(1),a_0$ are units. Consequently at most
two nonzero $z$ make the derivative vanish. For $\ell\ge11$,
the three squares $1,4,9$ are distinct and nonzero. Test them
in that order and retain the first with $F_z'(1)\ne0$.
This is a deterministic three-choice operation. Pair products,
the forced root and every prescribed character remain unchanged.

The nonsquare scan and all finite-field operations have polynomial
cost because $\ell\le2J^2$. There is no unproved least-nonsquare
bound, random rescaling or search for a prime with a desired
Frobenius class.

## 4. Simultaneous integer lifts and the acquired field

Apply Section 3 independently at each row prime, obtaining nonzero
residues $c_{i,\nu}$. The moduli $4,N,\ell_1,\ldots,\ell_a$ are
pairwise coprime. Let

$$
                        Q=4N\prod_{\nu=1}^a\ell_\nu.
$$

For each $i$, CRT acquires the unique $d_i\in[0,Q)$ satisfying

$$
 d_i\equiv0\pmod4,\qquad d_i\equiv R_i\pmod N,\qquad
 d_i\equiv c_{i,\nu}\pmod{\ell_\nu}\quad(1\le\nu\le a).
$$

Set $C_i=d_i+Q(i-1)$. Since $R_i$ is a unit, $d_i$ is a
nonzero multiple of four, and hence

$$
  Q(i-1)+4\le C_i\le Qi-4,\qquad
  C_{i+1}-C_i\ge8,\qquad C_i\equiv0\pmod4,\qquad C_2>t.
$$

Construct

$$
                 F(Y)=2+(Y+N)^{2r}
                    \left(\prod_iq_i(Y)\right)(Y+t).
$$

The polynomial $F(X-N)$ is monic, reduces to $X^d$ modulo two,
and has constant term exactly two, where $d=2s+2r+1$.
It is Eisenstein at two, so the field $K=\mathbb Q(\alpha)$ is
actually acquired. No irreducibility rejection is required.

The [integral inverse identities](reference-power-gate.md#2-field-and-integral-unit-certificates)
give explicit polynomials representing the units
$U_i=q_i(\alpha)/(\alpha+N)^2$ and their inverses.
They map to the original $R_i$ under $\alpha\mapsto1\bmod N$.
The derivative gate from Section 1 is still valid because its
formula depends only on those residues.

The [real-sign proof](adjacent-seed-square-candidates.md) uses the
positive even ordered coefficients, their separation and $C_2>t$,
not their old upper bounds. It applies to these lifts for both
reference powers, as in the
[two-reference extension](reference-power-gate.md#3-the-candidate-span-survives-both-choices).
Every designated $A_j=U_{2j}U_{2j+1}$ is totally positive.
Since all $C_i$ are congruent modulo four, the
[dyadic period-four theorem](dyadic-quadratic-squareclasses.md)
makes every $A_j$ a square in the unique dyadic completion.
These properties also hold for every product of the $A_j$.

At the row prime $\ell_\nu$, the factor $Y-1$ of $F\bmod\ell_\nu$
is simple by construction. Each $L(1)$ and $q_i(1)$ is nonzero.
The resulting residue character of $A_j$ is exactly
$(-1)^{M_{\nu j}}$, since its denominator $L(1)^4$ is a square.
Thus the supplied matrix is an actual acquired character matrix.

## 5. What the prescribed matrix proves about global squares

Define the actual global-square kernel

$$
 \mathcal H=\left\{b\in\mathbb F_2^k:
                         \prod_jA_j^{b_j}\in K^{\times2}\right\}.
$$

Then

$$
                              \mathcal H\subseteq\ker M.
$$

For completeness, this implication does not assume that a global
square root belongs to the power order. If $\beta^2=A^b$, then
$\beta$ is integral, and the
[derivative-multiplier theorem](mixed-unit-square-readout.md)
gives $F'(\alpha)\beta=T(\alpha)$ with $T\in\mathbb Z[Y]$.
Use the actual integral polynomial representing $A^b$. The
identity $T^2=F'^2A^b$ modulo $F$ reduces at $Y=1$ modulo
$\ell_\nu$. Since $F'(1)\ne0$ there, it supplies a residue
square root. Hence the prescribed row annihilates $b$.
This is the simple-factor guard in the
[local-character filter](local-square-character-filter.md).

In particular, if $q=\mathrm{rank}_{\mathbb F_2}M$ and $c$ is
the global squareclass rank of the $A_j$, then $c\ge q$.
An identity matrix therefore acquires a source with
$\mathcal H=0$ on every field-producing branch, even though all
pair products pass the real and dyadic tests. An all-zero matrix
only forces the chosen finite characters to vanish; it does not
force any global square or exclude other nonzero character rows.

The theorem acquires arbitrary finite local constraints. It does
not identify the global kernel with the common kernel of those
constraints.

## 6. A prescribed one-dimensional candidate kernel

Fix any supplied nonzero $b_*\in\mathbb F_2^k$ before private readout.
For the complete polynomial-cost proposal, use a fixed vector
(for example $\mathbf e_1$), or acquire it from public data in
polynomial work and include that work in the proposal.
Acquire a matrix whose row space is $b_*^\perp$. Explicitly choose
$i_*$ with $b_{*,i_*}=1$ and, for every $j\ne i_*$, use the row

$$
                     \mathbf e_j+b_{*,j}\mathbf e_{i_*}.
$$

These $k-1$ rows are independent and have common kernel
$\langle b_*\rangle$. For $k=1$ the matrix is empty.
Apply the preceding construction with this matrix. It gives

$$
                    \mathcal H=0
                 \quad\text{or}\quad
                    \mathcal H=\langle b_*\rangle.
$$

One exact global square query on $A^{b_*}$ therefore decides
whether $\mathcal H$ is nonzero. Factorization over the explicitly
supplied number field, or the
[ratio norm-resultant test](ratio-square-specializations.md),
acquires a square root when one exists. The degree and expanded
coefficient sizes of this single query are polynomial. No
enumeration of $2^k$ parities or search for further separating
characters is needed for this new source.

If $\beta^2=A^{b_*}$, the derivative-multiplier readout is legal
modulo $N$ by Section 1. It gives a public root $w$ of
$\prod_j(R_{2j}R_{2j+1})^{b_{*,j}}$. The saved private root

$$
                         z=\prod_j(x_{2j}x_{2j+1})^{b_{*,j}}
$$

is uniform on all four roots of that same value, conditional on
the entire public construction and query result. Therefore a gcd
comparison of $z$ and $w$ factors $N$ with probability exactly
$1/2$.

This is not a claimed improvement in the complete factoring
exponent: $k=1$ already permitted a single query. The new
acquisition theorem prescribes the whole finite character rank
for growing $k$, while retaining the full original root law.
It leaves a concrete square-frequency question for the resulting
changed coefficient distribution.

## 7. Complete bit costs and the actual remaining frequency

All public local choices above are deterministic. With
$J=a+3n+10$, the modulus and coefficient sizes satisfy

$$
 \log_2Q=O\bigl(n+a\log(n+a)\bigr),\qquad
 \log_2(1+C_i)=O\bigl(n+a\log(n+a)+\log s\bigr).
$$

The expanded degree is $2s+2r+1=O(s)$; the polynomial, unit
representatives, inverses and query products have polynomial
coefficient lengths in $n,s,a$. Sieve construction, the bounded
nonsquare scans, three derivative tests per row, CRT, polynomial
arithmetic and the one global query have polynomial bit cost.
Only acquisition of fresh uniform original unit seeds has
expected rather than deterministic cost in this construction.
All failed source draws and gcd branches are charged.

No public step inspects a private choice within a fixed square
fiber. Thus conditioning on the prime menu, all local residues,
the coefficient lifts, the selected field and the square-test
outcome leaves exactly the same independent private fibers.
This assertion includes matrices or $b_*$ chosen from the public
images. It does not permit choosing them from previously exposed
private comparisons on the same fibers.

For a fixed input $N$ and a specified public rule for $b_*$, let
$\rho_N$ be the probability that this complete fresh proposal
reaches a field and $A^{b_*}$ is a global square. Set this event
to false on earlier proper-factor exits. Let
$\rho_{\mathrm{fac}}$ be the probability of those disjoint exits,
and let $\mu_N$ bound the complete mean proposal cost, including
failed square queries and the final readout. The useful-square
contribution to success is exactly $\rho_N/2$. Fresh restarts give

$$
 \mathbb E T_N
   \le\frac{\mu_N}{\rho_{\mathrm{fac}}+\rho_N/2}
   \le\frac{2\mu_N}{\rho_N}\qquad(\rho_N>0).
$$

No independence between proposal cost and success is required.
The same bound applies under uniform conditional bounds over
surviving histories.

The remaining estimate is the actual $\rho_N$ under this fully
specified source law. Enforcing $k-1$ independent local rows may
reduce that probability, and no comparison with the older lift
law is proved. Polynomially many acquired local conditions do
not by themselves supply a positive lower bound for it.
