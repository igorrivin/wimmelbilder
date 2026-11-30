# Two unramified classes from three clustered primes

There is a polynomial-cost source of two explicitly represented
everywhere-unramified quadratic classes in one monic degree-seven field.
It uses three clustered prime coordinates and two complete saved-root
fibers. Its coefficient and ideal construction needs no factorization
of an integer norm, discriminant or calibration constant.

The two classes have independent incidences in the two original saved
seeds. Three exact square tests find their entire useful kernel. A lower
bound for the probability of a nonzero kernel under this particular
source is not supplied here.

## 1. The acquired prime cluster and its public map

Let $N=pq$ for distinct odd primes and let $n$ be its bit length.
Use the [cluster source](short-prime-cluster-source.md), with its
same-modulo-eight refinement, to acquire a factor or three distinct
unit primes

$$
 v,\quad u_1=v+\delta_1,\quad u_2=v+\delta_2
 \quad\text{in }(N/2,N),
$$

$$
 0\lt\delta_1,\delta_2\le H=\mathrm{poly}(n),\qquad
 \delta_1\ne\delta_2,\qquad
 \delta_1\equiv\delta_2\equiv0\pmod8.
$$

The source retains independent private roots

$$
 h_i^2=R_i=u_i/v\pmod N,\qquad i=1,2,
$$

with all sixteen choices equally likely conditional on the public
transcript. Its complete expected source-or-factor work is polynomial.
Its initial trial division also guarantees $p,q>H$ on the continuing
branch. Thus every nonzero pair difference is an acquired $N$-unit.
All differences have $O(\log n)$ bits, so complete determinant
factorizations can, if wanted, be obtained by polynomial trial division.
They are not needed by the field construction below.

Translate the three field nodes to

$$
 a_0=0,\quad a_1=\delta_1,\quad a_2=\delta_2,\qquad
 g=-v,
$$

$$
 L(X)=\prod_{i=0}^2(X-a_i),\qquad
 P=\delta_1\delta_2|\delta_1-\delta_2|>0.
$$

The eventual common residue map sends the new field generator to
$g\bmod N$. In particular

$$
 L(g)=-v u_1u_2
$$

is an explicitly invertible residue. Translation changes no pair
determinant.

## 2. A large, unfactored, coprime calibration

Acquire an auxiliary prime $\ell>10^4$ with

$$
 \gcd(\ell,2NP)=1.
$$

A sieve over polynomially many small candidates suffices: the number
of distinct prime divisors of $2NP$ is bounded by its bit length.
A proper gcd with $N$ is an allowed factor exit. All nodes are
distinct modulo $\ell$.

Define known positive integers

$$
 B_0=H^3+H^6(H+\ell),\qquad
 B_1=6\ell N^2H^3,\qquad Z=2\ell NP,
$$

$$
 K=1+\left\lfloor\frac{B_0+B_1+1}{Z}\right\rfloor,
 \qquad C=1+ZK.
$$

Consequently

$$
 C>B_0+B_1+1,\qquad C\equiv1\pmod{2\ell NP}.
$$

In particular $C$ is odd and coprime to $N,\ell,P$. Its numerical
value may be large, but its bit length is polynomial in $n$.
It is not factored. The large value supplies an explicit real-sign
bound; the congruence supplies the needed local units.

## 3. A paid irreducible degree-seven polynomial

Over $\mathbb F_\ell$, sample a monic quartic $\bar Q$ uniformly
and test

$$
 \bar F=1+\bar L\bar Q
$$

for irreducibility. This samples exactly the $\ell^4$ monic
degree-seven polynomials in the progression $1\bmod\bar L$.

Here is a uniform count. Put $q=\ell$. The squarefree modulus
$\bar L$ has degree three and $\Phi(\bar L)=(q-1)^3\lt q^3$.
Character orthogonality and Weil's bound for the inverse roots of
nonprincipal Dirichlet $L$-polynomials give

$$
 \Psi(7;\bar L,1)
 \ge \frac{q^7}{\Phi(\bar L)}-2q^{7/2}-3.
$$

The constant three safely bounds the omitted principal-character
weights at the three linear factors of $\bar L$. Since seven is
prime, the nonprime terms in this weighted count are only seventh
powers of linear polynomials, of total weight at most $q$.
The number of irreducibles is therefore at least

$$
 \frac{q^4-2q^{7/2}-q-3}{7}\ge\frac{q^4}{14}
 \qquad(q>10^4).
$$

Thus each trial succeeds with probability at least $1/14$.
The character argument is only a proof of the rate; the algorithm
does not enumerate characters. The relevant orthogonality,
degree and Weil bounds are proved in
[Rudnick's prime-polynomial progression notes](https://www.math.tau.ac.il/~rudnick/courses/analytic%20number%20theory%202022/lecture_7_PPT_%20for_APs.pdf),
Theorems 1 and 5 and Section 2.1.

Divide $\bar Q-1$ by $\bar L$:

$$
 \bar Q-1=\bar L\bar T+\bar V,\qquad
 \bar T=X+\bar t,\quad \deg\bar V\le2.
$$

Lift $t$ and the three coefficients of $V_0$ to $[0,\ell-1]$.
Put $T=X+t$. Since $C\equiv1\bmod\ell$, the initial polynomial

$$
 F_0=C^2+L(1+LT+CV_0)
$$

has reduction $\bar F$. Its degree is seven and it is monic.

## 4. Root and derivative calibration in two coefficients

The residue $\ell C L(g)$ is a known $N$-unit. Choose
$0\le c_0\lt N$ such that

$$
 F_0(g)+\ell C L(g)c_0=0\pmod N.
$$

Let $F_1=F_0+\ell C Lc_0$. Next choose $0\le c_1\lt N$ such that

$$
 F_1'(g)+\ell C L(g)c_1=1\pmod N.
$$

Define the final polynomials

$$
 V=V_0+\ell c_0+\ell c_1(X-g),\qquad
 Q=1+LT+CV,
$$

$$
                         F=C^2+LQ.
$$

The second correction leaves the value at $g$ fixed, since it
contains $X-g$. Its derivative contribution at $g$ is exactly
$\ell C L(g)c_1$. Therefore

$$
                    F(g)=0,\qquad F'(g)=1\pmod N.
$$

These changes preserve the reduction modulo $\ell$, monicity and
all three exact targets

$$
                         F(a_i)=C^2.
$$

The field $K=\mathbb Q(\alpha)$, $F(\alpha)=0$, is consequently
acquired and has degree seven. The written order is
$\mathcal O=\mathbb Z[\alpha]$. Every choice made here is public
or uses fresh randomness independent of the saved roots.

## 5. One real-sign estimate for both useful products

For $x\in[0,H]$, all three factors of $L(x)$ have absolute
value at most $H$, and $|T(x)|\le H+\ell$. Also $|g|\lt N$ and
$H\lt N$, so the chosen coefficient bounds give

$$
 |V(x)|\le
 \ell(1+H+H^2)+\ell N+\ell N(H+N)
 \le 6\ell N^2.
$$

Consequently

$$
 |L(x)+L(x)^2T(x)|\le B_0,\qquad
 |L(x)V(x)|\le B_1.
$$

The initial choice of $C$ implies

$$
 F(x)\ge C^2-CB_1-B_0>0
 \qquad(0\le x\le H).
$$

No real root is in the node hull. Every real embedding of $K$
therefore sends $\alpha$ either below all three nodes or above
all three. The two integral, nonzero elements

$$
 \gamma_1=\alpha(\alpha-\delta_1),\qquad
 \gamma_2=\alpha(\alpha-\delta_2)
$$

are totally positive. No claim about the full signature is needed.

## 6. Every atom has an explicit square ideal

Write $x_i=\alpha-a_i$ and

$$
 L_i(X)=L(X)/(X-a_i),\qquad
 D_i=L_i(a_i),\qquad J_i=L_i(\alpha)Q(\alpha).
$$

The actual identities are

$$
 x_iJ_i=-C^2,\qquad
 Q(a_i)=1+CV(a_i),\qquad \gcd(C,D_i)=1.
$$

Thus $\gcd(C^2,D_iQ(a_i))=1$. Extended Euclid acquires integers
$r_i,s_i$ with

$$
                  r_iC^2+s_iD_iQ(a_i)=1.
$$

The polynomial $L_iQ-D_iQ(a_i)$ is divisible by the monic
$X-a_i$; let its integer quotient be $E_i$. At $\alpha$,

$$
 1=x_i(-r_iJ_i-s_iE_i(\alpha))+s_iJ_i.
$$

For the actual ideal $I_i=(x_i,C)\subseteq\mathcal O$, its square
is contained in $(x_i)$ because $C^2=-x_iJ_i$. The last Bezout
identity gives the reverse containment:

$$
 x_i=x_i^2(-r_iJ_i-s_iE_i(\alpha))-s_iC^2\in I_i^2.
$$

Hence

$$
                            I_i^2=(x_i).
$$

In particular $I_i$ is invertible, with fractional inverse
$x_i^{-1}I_i$. Its HNF basis and the displayed certificates are
acquired by polynomial integer arithmetic. This is a written-order
certificate and requires no maximal-order computation.

For completeness, the finite valuations can be read directly.
The nonzero integer norm of $x_i$ is $-C^2$. A prime ideal
dividing $x_i$ consequently lies over a rational prime dividing
$C$. Such a prime does not divide $D_i$, and the root equation
gives $J_i\equiv D_i\not\equiv0$ in its residue field.
It follows that

$$
                  v_{\mathfrak p}(x_i)
                        =2v_{\mathfrak p}(C).
$$

Every finite valuation is even, including at index primes.
Since $C$ is odd, all three atoms are units at every dyadic prime.

## 7. Dyadic and real splitting; the two original parities

At a dyadic place, $x_i$ is a unit, and the node differences are
divisible by eight. Therefore

$$
 \frac{x_j}{x_i}
       =1+\frac{a_i-a_j}{x_i}\in1+8\mathcal O_{\mathfrak p}.
$$

Such a unit is a square in the dyadic completion: its distance
from one has valuation at least $3v_{\mathfrak p}(2)$, strictly
greater than $2v_{\mathfrak p}(2)$, so Hensel's criterion applies.
Every pair product $x_ix_j$ is consequently a local square.

Together with Section 5 and the even finite valuations, this shows
that each quadratic algebra

$$
                       K(\sqrt{\gamma_i})/K
$$

is unramified at every finite place and split at the real and
dyadic places. If the class is globally square, the quadratic
algebra is split; otherwise it defines an unramified quadratic
character of the ordinary ideal class group.

The legal public map has $\alpha\mapsto g=-v$. Hence

$$
 \gamma_1(g)=v u_1=v^2R_1,\qquad
 \gamma_2(g)=v u_2=v^2R_2.
$$

These are two independent original saved-seed incidences.
Test $\gamma_1,\gamma_2,\gamma_1\gamma_2$ for global squares,
or use the [complete reader](number-field-square-kernel.md).
All tests and acquired root coordinates have polynomial cost
at this fixed degree.

An acquired global root is evaluated by the standard trace-dual
readout: integral roots lie in
$F'(\alpha)^{-1}\mathbb Z[\alpha]$, and $F'(g)=1\bmod N$.
No nonunit rational denominator in a displayed root is inverted.
Dividing the first two public roots by $v$, or the third by
$v^2$, gives a root of $R_1$, $R_2$ or $R_1R_2$, respectively.
Verify the final square equation.

If the useful binary kernel has dimension $r\in\{0,1,2\}$, its
independent comparisons succeed with conditional probability
$1-2^{-r}$. Let $\tau_N$ denote the raw probability of $r>0$
under this exact source, and let $\mu_N=\mathrm{poly}(n)$ be
its complete mean construction, test and readout cost. If
$\tau_N>0$, fresh repetition costs at most

$$
                            2\mu_N/\tau_N.
$$

No positive lower bound for $\tau_N$ is asserted. The defining
identity $L(\alpha)Q(\alpha)=-C^2$ does not add an independent
known-root helper or an extra saved seed. All public processing
preserves the cluster source's sixteen conditional private fibers.

The [Lean scope](clustered-source-formalization.md) separates the
finite conic chart and actual square-ideal identities from the
ordinary prime count, irreducible-polynomial supply, local-field
arguments and complete expected-work proof.
