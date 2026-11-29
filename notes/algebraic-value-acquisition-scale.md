# The algebraic value cost after removing the square certificate

The [S-unit readout](s-unit-relation-readout.md) removes the current
factorial-size square certificate. A second charge of the same growth
order remains in the reviewed parent epoch: rejection of nonsmooth
algebraic values. Even granting free rational eligibility, the retained
algebraic-value search has a one-third cost balance.

This note analyzes the actual coefficient windows, point domains and
density-based search estimates in the
[multilevel source](https://crypto.sjtu.edu.cn/factoring.pdf), equations
(B.4), (B.32), (B.34)–(B.35) and Appendix F.1. It is not a lower bound
for factoring, for early factor exits, or for a new sampler that uses
the field and the arithmetic mask jointly. The inspected PDF is pinned
in the [bootstrap proof](recursive-factorization-bootstrap.md).

## 1. The final algebraic smoothness parameter

Write $L=\log N$, $n=\mathrm{bitlength}(N)$,
$m_b=\mathrm{bitlength}(n)$ and $b=\log B$. Retain the source windows

$$
 M=\lfloor N^{1/d}\rfloor,\qquad E=2^{d^2m_b},\qquad
 V_i=Y_i^6,\qquad W=M^2V_0^2E^4,
$$

$$
 H=2^{d+20}d^{10}WE^4,\qquad h=2H+1,\qquad
 X_i=16(d+2)hMV_i^d.
$$

Here $H,h$ are the coefficient-window parameters, not a square-residue
cutoff. At the last active transition the next smoothness bound is
$y=B$, and the incoming prime satisfies $B<\ell\le Y_i$. In particular,

$$
 \frac{2X_i}{\ell}>
 2^{d+26}(d+2)d^{10}
 M^3Y_0^{12}E^8Y_i^{6d-1}.
$$

Thus the actual reference parameter $u_a=\log(2X_i/\ell)/b$ obeys

$$
 u_a\ge
 \frac{3\log M+12\log Y_0+8d^2m_b\log2}{b}
 +(6d-1)\frac{\log Y_i}{b}.
$$

Since $Y_i\ge B$, $m_b\log2\asymp\log L$, and
$\log M\ge L/d-\log2$, this gives, on the admitted large-input ranges,

$$
 u_a\gtrsim U_L(d,b):=
       \frac{L}{db}+d+\frac{d^2\log L}{b}.
$$

For example $L/d\ge2\log2$ makes $\log M\ge L/(2d)$.
Larger degrees already have $d\log(d+1)$ above the scale considered
below. No square-certificate length was used in these inequalities.

If the schedule has only a top transition, its whole algebraic value
must be $B$-smooth. The reference is $2X_0$, with no division by its
rational parent prime. Dropping that division only strengthens the bounds.
The rational top cofactor division therefore does not remove this charge.

## 2. Which search cost these inequalities price

For a fixed rational environment and an internal prescribed root,
let $\mathcal A_\ell$ be the actual rationally eligible point set.
Proposition B.6 gives

$$
 \mathbb E_{\nu_g}[Z_\ell\mid R_\ell]
   \asymp |\mathcal A_\ell|\,
       \widehat\rho(2X_i/\ell,B),\qquad
 \widehat\rho(x,B)=\frac{\Psi(x,B)}x.
$$

The concentration theorem compares the realized count with this mean
on its good-field event. Consequently even an acquired uniform draw
from $\mathcal A_\ell$ retains this algebraic rejection factor.
The top mean has the same statement with $2X_0$, used through the
source's field-pool analysis; no additional concentration theorem for
each fixed top field is asserted. A sampler that chooses
points using the particular field's smooth values would change this
mechanism and is outside this cost argument.

Within the source's retained smooth-number ranges,

$$
 \log\bigl(1/\widehat\rho(x,B)\bigr)
       =(1+o(1))u\log u,\qquad u=\log x/\log B\longrightarrow\infty.
$$

Bounded $u$ only gives a bounded term. The explicit base is still
written and costs $\exp(\Omega(b))$. Therefore a budget retaining
that base and the reciprocal-density algebraic search must cover

$$
 \mathcal E_L(d,b)=
       \max\{b,\ U_L(d,b)\log(2+U_L(d,b))\}.
$$

This prices the reviewed acquisition estimate. It does not assert
that every run pays a reciprocal-density wait: caps, failures and
early factor exits remain part of the complete algorithm. Retuning
outside the uniform analytic ranges would also require a new proof.

## 3. The balance still has exponent one third

For real $b\ge1$ and integers $d\ge3$,

$$
 \inf_{d,b}\mathcal E_L(d,b)
       =\Theta\bigl(L^{1/3}(\log L)^{2/3}\bigr).
$$

For the lower bound, put $U=U_L(d,b)$ and
$T=\max\{b,U\log(2+U)\}$. Since $U\ge d$ and
$U\ge L/(db)$, we have $L\le bU^2$. Also
$U\le C T/\log(2+T)$ for an absolute $C$ when $T$ is large:
if $U\le\sqrt T$ this is immediate, and otherwise
$\log(2+U)\ge\tfrac12\log T$ gives it from the definition of $T$.
Hence $L\le C^2T^3/\log^2(2+T)$. This implies $T\ge L^{1/4}$
eventually and then
$T\gtrsim L^{1/3}(\log L)^{2/3}$.

Conversely take an odd
$d\asymp(L/\log L)^{1/3}$ and
$b\asymp L^{1/3}(\log L)^{2/3}$. Each term of $U_L$ is $O(d)$,
so the cost ledger has the stated upper order. The original last transition has
$\log Y_i=O(b)$ and $\log Y_0=O(L/d)$, and its exact reference
parameter has this order up to the fixed cutoff constants.

The two terms $L/(db)$ and $d$ already force the lower bound.
The extra $d^2\log L/b$ from the actual coefficient window agrees
with the same optimum. In particular the algebraic value reproduces
the $d\log d$ cost even after the certificate constructor is removed.

## 4. What operation would change this calculation

Evaluating the same norm through a tower does not change the integer
whose smoothness is tested. For a tower of relative degrees $r_i$,
the usual log-height majorants compose as
$h_{i+1}\le r_i h_i+c_i$; unfolding retains the product degree
$d=\prod r_i$. Splitting one rejection event into successive tests
also retains its probability: the conditional probabilities multiply
to the probability of their conjunction. There is no independence
assumption in this identity. A new tower family or an acquired
conditional norm fiber could change the argument, but would need
its own shared-field distribution and cost proof.

The concrete joint fiber can be written in the source's actual
coordinates. Put $t=rv-Qu$, $C=Q\ell$, and
$\lambda=(r-Qs)^{-1}\bmod C$. On an internal prescribed-root lattice,
the retained source range has $3V/4<C$, so there is at most one
denominator representative and

$$
 v=[\lambda t]_C,\qquad u=(rv-t)/Q,
 \qquad MV/16\le t\le MV/8.
$$

Its retained predicates are

$$
 t\in S_B,\quad V/2<v\le3V/4,\quad P^-(v)>B,
 \quad 0<|F(u,v)|/\ell\in S_y.
$$

The [smooth-shell source](tilted-smooth-shell-source.md) acquires the
first marginal. The [exact modular fiber](smooth-value-modular-window.md)
retains the short interval and roughness; merely rejecting that mask
does not acquire it cheaply. To change the cost ledger, the next shared acquisition
must retain the field-value predicate as well, for the fixed public
$g,F,\ell,s$ used by the descent. Exact prefix counts or an explicitly
normalized conditional sampler for this joint predicate would be an actual operation
to analyze; a fresh unrelated smooth integer or a separately resampled
field is not that operation. Any improved complete bound must then
charge this construction and recheck the resulting parent and child
laws. No such faster joint acquisition is asserted here.
