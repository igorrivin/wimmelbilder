# Monic completion with an acquired modular root

An integral interpolant with quadratic seed remainders and linear
helper values can be completed to a monic polynomial with the required
modular root by choosing one public integer. This removes monicity
and the modular-value test as rejection conditions in this branch.
The extra degree is charged in the component rank condition; no
favorable signature or helper independence is assumed.

## 1. The actual supplied interpolant

Fix $N=pq$ with distinct odd primes. Let $s,m\ge1$, and choose
distinct positive integers $C_i$ that are units modulo $N$, together
with distinct public integers $a_1,\ldots,a_m$ such that

$$
                         a_1=0,
                         \qquad a_j=0\pmod N.
$$

Put

$$
 \begin{gathered}
 k_i(Y)=Y^2+C_iY-1,\qquad H=\prod_{i=1}^s k_i,\\
 B_m(Y)=\prod_{j=1}^m(Y-a_j),\qquad
 \widetilde H=H B_m,\qquad d_0=2s+m.
 \end{gathered}
$$

Supply nonnegative exponents $e_i$ and an actual integral polynomial
$P_e$ of degree below $d_0$ satisfying

$$
           P_e\equiv Y^{2e_i}\pmod{k_i},
           \qquad P_e(a_j)=1\quad(1\le j\le m).
$$

These are the positive remainders of a completion polynomial, not
the negative remainders of the earlier anchor. The
[full integral period kernel](integral-exponent-period-kernel.md)
acquires and uniformly samples precisely such simultaneous integral
remainders inside a **verified** prime-power period family. Its full
coordinate-period tests must pass; pair compatibility alone is not
the premise here. After sampling, the integer coefficients of $P_e$
are expanded and charged. Alternatively, the theorem below accepts
any explicitly supplied $P_e$ with these exact properties.

The seed source supplies saved roots $x_i$ with
$x_i^2=R_i=C_i\pmod N$. Conditional on every preceding history and
the current public data, their four-root fibers are independent and
uniform. All choices of lifts, exponents and helper centers use only
public data and independent public coins. This source condition is
not inferred from the interpolation equations.

## 2. One explicit coefficient supplies the root

Since $k_i(1)=C_i$ and $1-a_j=1\pmod N$,

$$
                    \widetilde H(1)=\prod_i C_i\pmod N
$$

is a unit. Compute its inverse by the extended Euclidean algorithm
and choose the least nonnegative representative

$$
                   t=-1-P_e(1)\widetilde H(1)^{-1}\pmod N.
$$

Define the literal polynomial

$$
                         F_t(Y)=(Y+t)\widetilde H(Y)+P_e(Y).
$$

It has the following exact properties:

* $F_t$ is monic of degree $d_0+1=2s+m+1$. The lower-degree
  interpolant cannot cancel its leading term.
* $F_t(0)=1$, because $a_1=0$ gives $\widetilde H(0)=0$ and
  $P_e(0)=1$.
* $F_t(1)=0\pmod N$ by the displayed choice of $t$.
* Every seed remainder and helper value is preserved:
  $F_t\equiv Y^{2e_i}\pmod{k_i}$ and $F_t(a_j)=1$.

The least-residue choice has at most $n=\mathrm{bitlength}(N)$
bits. Polynomial multiplication, evaluation, modular inversion and
coefficient addition acquire $F_t$ in deterministic polynomial work
in the expanded input and $n$. Relative to the coefficients of
$\widetilde H$ and $P_e$, the completion adds only $O(n)$ coefficient
bits. There is no modular-root rejection or search over $t$.

For period $M=p_0^a$ in the integral-kernel algorithm, its compact
preprocessing costs $\mathrm{poly}(s+m,p_0,a,L)$, where $L$ bounds
the supplied coefficient and center bits. Expanding $P_e$ for
$0\le e_i<M$, and the present completion, cost
$\mathrm{poly}(s+m,M,L,n)$. The numerical $M$ is charged; compact
exponent sampling does not give a free expanded polynomial.

## 3. Units and evaluation survive actual factor extraction

The norm of $Y$ in the quadratic order defined by $k_i$ is $-1$.
Consequently the preserved even-power remainder gives

$$
                      \mathrm{Res}(F_t,k_i)=1.
$$

For a linear helper,

$$
                    \mathrm{Res}(F_t,Y-a_j)=(-1)^{d_0+1},
$$

because $F_t(a_j)=1$. Thus all seed and helper resultants are units
in $\mathbb Z$, without an unproved norm equation.

Apply [factor-or-field extraction](factor-or-field-extraction.md):
factor $F_t=\prod_\nu f_\nu^{b_\nu}$ over $\mathbb Q$ and compute
$\gcd(f_\nu(1),N)$. Return any proper factor. Otherwise some
component has $f_\nu(1)=0\pmod N$; choose a component satisfying
the rank test below, or reject if none does. Irreducibility of the
whole $F_t$ is not an input condition.

In every component, all integer component resultants are $\pm1$,
since their products are the displayed $\pm1$. Hence

$$
          U_i=k_i(\alpha),\qquad V_j=\alpha-a_j
$$

are actual integral global units, with inverses already in the
power-basis order by the multiplication-matrix adjugate. In a
selected full-gcd component, evaluation $\alpha\mapsto1$ sends

$$
                       U_i\longmapsto C_i=R_i,
                       \qquad V_j\longmapsto1\pmod N.
$$

There is no denominator or derivative gate. Repeated factors do
not affect these conclusions.

## 4. The added degree has an explicit rank charge

For each candidate component acquire the actual free rank $h_\nu$
of the supplied helpers and retain an independent subset of the
original units, as in the
[several-helper readout](several-kernel-unit-readout.md). Its
sufficient component condition is

$$
                            d_\nu+r_\nu\le2s+2h_\nu,
$$

where $d_\nu$ is the component degree and $r_\nu$ its real-root
count. The case $h_\nu=0$ uses the original seed-only criterion.
The measured generated-rank test can also certify a model when
this sufficient ambient condition fails.

For an irreducible completion of the full degree $2s+m+1$, the
ambient inequality becomes exactly

$$
                         m+1+r\le2h.
$$

If all $m$ helpers are independent, this is $r\le m-1$. If their
rank drops, the allowed real-root count drops accordingly. Counting
the raw $m$ helper polynomials as independent would be invalid.
Likewise, independence in a product of components cannot be used
as independence in the selected field. All component ranks and
signatures are tested on the actual extracted data.

Thus one linear completion factor buys an acquired modular root at
the cost of one degree beyond $\widetilde H$. Several independent
helpers can accommodate that degree and still permit real roots.
No claim is made that a sampled interpolant typically has this
signature or the necessary helper rank. Small eligible components
may also suffice even when the whole polynomial fails the displayed
full-degree test.

## 5. Source law and the remaining bootstrap cost

The new coefficient $t$, the polynomial $F_t$, its factorization and
component choices depend only on public data. Therefore the full
conditional private-root fibers survive this completion. The
several-helper readout uses only the original seed roots; no helper
is counted as a new private direction. Its comparison failures still
require a fresh admitted model or a separately proved fresh direction.

This branch now has three remaining admission requirements: a useful
verified coordinate period, sufficient actual helper rank, and an
eligible component signature or generated-rank deficiency. Monicity
and the modular root are acquired after the supplied integral
interpolant, rather than additional rejection events. The method
does not prove a favorable probability for those remaining events.

For the following whole-work envelope, impose an additional source
cost premise. Every complete proposal, conditional on its entire
preceding history, has expected charged work at most
$\mathrm{poly}(n,M)$. This includes generating the seeds, lifts and
helper centers, choosing the prime, acquiring or testing the period,
expanding the interpolation and doing the component tests. Here $M$
is a common numerical period cap for the run; outcomes with no
suitable period or an oversized period are charged rejections.
Assume also polynomially many atoms and helpers with polynomial
input-bit bounds, and a uniform history-conditional probability at
least $\rho$ of admission or a proper-factor exit. Merely bounding
the lengths of the resulting input descriptions would not pay for
their generation.

If the helper-rank cap is $h$, the acquired operations and the
bounded-key readout then give the conservative whole-work envelope

$$
                    \rho^{-1} n^{O(h+1)}M^{O(h+1)}.
$$

This formula requires the stated admission and per-proposal bounds;
it does not assert them. In particular, $M\le n^{O(1)}$ and
$\rho\ge n^{-O(h+1)}$ would give $n^{O(h+1)}$ total expected work.
With $h=O(\log\log n)$ this would be a slowly growing exponent,
and fixed $h$ would give polynomial work. The present arithmetic
has not supplied either a uniform admission theorem or a recurrence
that reduces the previous whole-algorithm exponent to this scale.

All acquisition, rank, cost and probability arguments here are
ordinary mathematics. No new Lean statement or complete factoring
bound is claimed.
