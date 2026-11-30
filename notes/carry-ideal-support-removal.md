# Carry probes that remove the old ideal support

Use the acquired field and records from the
[low-height construction](incremental-low-height-records.md).
Write $`\mathcal O=\mathbb Z[\alpha]`$, with monic irreducible
$`f\in\mathbb Z[T]`$ of degree $`d`$, and let $`g\pmod N`$ be its
public simple root. One retained record supplies

$$
\xi=a-b\alpha,\quad \mathrm{Nm}(\xi)=s^2,\quad
J=(s,\alpha-q),\quad
J^2=(\xi)=(s^2,\alpha-q),\quad bq=a\pmod{s^2}.
$$

Here $`s>0`$, $`V/2<b\le V`$, $`0<a<b`$, and
$`\gcd(b,s)=\gcd(s,N)=1`$. The inherited source window supplies the
denominator lower bound. The ideal $`J`$ is invertible in the written
order; no maximal-order computation is required. The public image
$`\xi(g)`$ is a unit modulo $`N`$.

## 1. Acquire an element with exactly the required first ideal layer

Choose the least positive integer $`t`$ with $`b^t\ge s`$, and test
$`t<d`$. The existing homogeneous carry constructs

$$
H_t(a,b)=s,\qquad \deg H_t=t,\qquad
\|H_t\|_1\le s/b^t+2tb\le1+2tb.
$$

This is the recursive digit construction, not a short-vector existence
assumption. Put $`h(T)=H_t(T,1)`$ and $`\beta=h(\alpha)`$. Since
$`\deg h<d`$ and $`H_t(a,b)=s\ne0`$, the element $`\beta`$ is nonzero.
Homogeneity gives

$$
b^t h(q)=s\pmod{s^2}.
$$

Thus $`h(q)=su`$ for an acquired integer $`u`$, with
$`b^tu=1\pmod s`$ and $`\gcd(u,s)=1`$. Polynomial division gives

$$
\beta=su+(\alpha-q)A,\qquad A\in\mathcal O.
$$

The second summand lies in $`J^2`$. Choose integers $`c,e`$ with
$`cu+es=1`$. The explicit reverse generator

$$
s=c\beta+es^2-c(\alpha-q)A
$$

therefore proves the actual ideal equality

$$
(\beta)+J^2=J.
$$

## 2. Replace the ideal and transport the retained root

Define

$$
J'=(\beta)J^{-1},\qquad \xi'=\beta^2/\xi.
$$

Since $`\beta\in J`$, the ideal $`J'`$ is integral. It is invertible,
and $`\beta^2\in J^2=(\xi)`$ makes $`\xi'\in\mathcal O`$.
Multiplying the previous equality by the acquired fractional inverse
$`J^{-1}=\xi^{-1}J`$ yields

$$
J'+J=\mathcal O,\qquad J'^2=(\xi').
$$

Hence every old prime-ideal factor has been removed. The rational
integers $`\mathrm{Nm}(J')`$ and $`s`$ may still share a prime: another
prime ideal above that rational prime can occur in $`J'`$.

All ideal arithmetic is exact polynomial work in the written data.
The divided-difference certificate $`\xi W_\xi=s^2`$ gives
$`\xi^{-1}=W_\xi/s^2`$ explicitly. It supplies both a basis for
$`(\beta)J^{-1}`$, followed by integral HNF, and the coordinates of
$`\xi'`$. The only displayed denominator is an $`N`$-unit.

Compute the exact positive integer

$$
R=\frac{|\mathrm{Res}(f,h)|}{s}
  =\mathrm{Nm}(J').
$$

The quotient is integral by invertible-ideal norm multiplicativity.
On the guarded branch below, $`R<N`$. Test $`\gcd(R,N)`$ before
factoring. A nonunit gcd is then a proper factor. Otherwise
$`\mathrm{Nm}(\beta)=\pm sR`$ is an $`N`$-unit, so $`h(g)`$ is a unit
as well: the integer resultant identity would otherwise force a
common prime divisor.

A saved root $`z^2=\xi(g)\pmod N`$ transports by the public unit

$$
z'=z\,h(g)/\xi(g),\qquad z'^2=\xi'(g)\pmod N.
$$

Multiplication by this unit is a bijection on the retained root fibers.
The new field squareclass is exactly the old one, because
$`\xi'=\xi(\beta/\xi)^2`$.

## 3. Charge the smaller recursive probe

Let $`H=\|f\|_1`$. For every complex root $`\alpha_j`$ of $`f`$,

$$
|h(\alpha_j)|\le(1+2tb)\max(1,|\alpha_j|)^t.
$$

Mahler measure $`\mathcal M(f)\le\|f\|_2\le H`$ consequently gives

$$
0<|\mathrm{Nm}(\beta)|\le H^t(1+2tb)^d.
$$

The source supplies
$`\log(2s)=O(m\log M+m^2\log V+m\log(m+1))`$,
$`\log b\asymp\log V`$ and $`\log M=O(\log V)`$.
Thus $`t=O(m^2+m+1)`$ is polylogarithmic for the stated record schedule.
The established coefficient bound is
$`\log H=\sqrt n\,\mathrm{polylog}(n)`$.
Thus

$$
\log_2|\mathrm{Nm}(\beta)|
\le t\log_2H+d\log_2(1+2tb)
\le(6/\kappa+o(1))n<n/512-o(n).
$$

Test the actual integer bound before a recursive call. Together with
$`t<d`$, it eventually holds for every fixed polylogarithmic record
schedule. The inherited finite-input fallback covers exceptions.
The new stage factors only $`R`$, with at most $`\lfloor n/512\rfloor`$
bits; the factor record for $`s`$ is reused.

This is a deterministic support-removal operation after initialization.
The tests $`R=1`$ and $`2R\le s`$ respectively acquire a unit
representative and a strict ideal-norm reduction. No frequency for
either event is proved. In general $`R`$ can exceed $`s`$, and $`J'`$
need not retain the linear presentation needed for this particular
carry. A complete exponent-lowering iteration still needs a bound on
the subsequent progress and stopping cost.

## 4. Finite verification

The two exports in
[CarrySupportRemoval.lean](../formalization/Wimmelbilder/CarrySupportRemoval.lean)
derive the displayed integral span equality from the literal Bezout
certificate, then substitute the acquired equality for $`J^2`$.
Frozen source SHA-256:
`54d87d885417cdd9ac113b2151436e45981e0c0d54c4e5c175a251fbe79f4bb3`.
The canonical target-only pinned check exited zero, with both reports
containing only `propext`, `Classical.choice` and `Quot.sound`;
log `/private/tmp/wimmelbilder-carry-support-removal-canonical-pinned-check.log`,
SHA-256 `a982e6cd37f040208983e1a9f66d32a32478dbe9e65655cceae032e56b1c68b5`.
Fractional-ideal cancellation, norm and height bounds, and root transport
are the ordinary proofs above. No stopping-rate theorem is attributed
to these finite checks.
