# Exact parity sections of the boundary binomial

Let $N>1$ be odd, work over $R=\mathbb Z/N\mathbb Z$, and let
$0\le B<N$. The required scalar is

$$
C_N(B)=\binom{N-1}{B}\pmod N.
$$

There is an exact coefficient-halving procedure whose denominator stays
a single encoded power. Its numerator remains an actual polynomial of
degree at most $B$. This gives a precise closed representation and
update, but not a polynomial acquisition bound in the bit length of
$N$. No numerical computation is asserted.

## 1. A denominator suited to halving

Set $d=B+1$ and $K=N-1-B$. The ordinary binomial series gives

$$
C_N(B)=[y^K](1-y)^{-d}.
$$

This series has coefficients $\binom{j+B}{B}$ and is defined over the
integers before reduction modulo $N$. Its denominator has constant term
one, so its formal inverse exists over $R$ without a unit test involving
an unknown prime.

For $b\in\{0,1\}$ define the actual parity section

$$
\Lambda_b\!\left(\sum_{j\ge0}a_jy^j\right)
   =\sum_{j\ge0}a_{2j+b}y^j.
$$

If $F(y)=P(y)/(1-y)^d$, then

$$
\Lambda_bF(y)=\frac{\Lambda_b(P(y)(1+y)^d)}{(1-y)^d}.
$$

Indeed, multiply the original numerator and denominator by $(1+y)^d$.
The denominator becomes $(1-y^2)^d$, and selecting a parity commutes
with multiplication by a series in $y^2$. Thus the exact update is

$$
P_0=1,\qquad
b_r=K_r\bmod2,\qquad
P_{r+1}=\Lambda_{b_r}(P_r(1+y)^d),\qquad
K_{r+1}=\lfloor K_r/2\rfloor.
$$

The invariant is $C_N(B)=[y^{K_r}]P_r/(1-y)^d$. At $K_r=0$, the
answer is $P_r(0)$. Every operation is division-free on integer
coefficients. Expressing parity selection by the equivalent evaluations
at $y$ and $-y$ uses division by two only; two is a unit modulo odd $N$.

## 2. The exact numerator state

If $\deg P_r\le d-1$, then

$$
\deg P_{r+1}\le
\left\lfloor\frac{\deg P_r+d-b_r}{2}\right\rfloor\le d-1
$$

whenever the numerator is nonzero; the coefficient-support version also
covers the zero polynomial. Hence at most $B+1$ coefficients suffice
for every numerator. Explicit coefficients of $(1+y)^d$ can be acquired
by division-free polynomial powering or Pascal updates. Schoolbook
multiplication then gives $O((B+1)^2\log(N+1))$ ring operations for the whole
halving calculation, with the initial power acquisition charged as
well. This is polynomial in the numerical cutoff, which may be
exponential in its bit length.

The two transition maps are concrete linear maps on this numerator
space. With out-of-range binomial coefficients interpreted as zero,

$$
(T_bP)_k=\sum_{i=0}^{B}P_i\binom{B+1}{2k+b-i}.
$$

Their repeated application is an exact shared-state contraction. A
short description of a transition does not acquire all its matrix
entries or its action on a compressed numerator.

There is also a three-parameter symbolic description. Put $D=2^r$ and
$\sigma=K\bmod D$. Then

$$
\frac{P_r(y)}{(1-y)^{B+1}}
  =\sum_{j\ge0}\binom{Dj+\sigma+B}{B}y^j.
$$

In particular, $P_r(0)=\binom{\sigma+B}{B}$. At the final step
$\sigma=K$, this is exactly the original requested scalar. Updating
$(D,\sigma,B)$ is cheap, but returning it is not an acquired scalar
readout. This is the concrete distinction between symbolic closure and
the missing evaluation procedure.

## 3. No pole cancellation under the binary updates

For any polynomial $A$,

$$
2(\Lambda_b A)(1)=A(1)+(-1)^b A(-1).
$$

Apply this to $A=P_r(1+y)^d$. Since $d>0$, its value at $-1$ is zero.
Consequently

$$
P_{r+1}(1)=2^{d-1}P_r(1),\qquad P_r(1)=2^{rB}.
$$

This value is a unit in $R$. Therefore $1-y$ does not divide $P_r$.
After reduction modulo any prime factor, the rational function has
pole order exactly $B+1$ at $y=1$ at every stage. No cancellation of a
common denominator factor reduces that order.

This is a statement about this rational-denominator representation.
The denominator itself still has a short power description. Its pole
order is not a lower bound for arbitrary scalar contraction or for
other symbolic representations.

## 4. General strides

The same calculation has a useful integer extension. For positive
integer stride $M$ and nonnegative offset $a$, let

$$
F_{M,a,B}(y)=\sum_{j\ge0}\binom{Mj+a+B}{B}y^j.
$$

The coefficient sequence is an integer-valued polynomial in $j$ of
degree $B$. Newton's finite-difference expansion gives

$$
F_{M,a,B}(y)=\frac{P_{M,a,B}(y)}{(1-y)^{B+1}},\qquad
\deg P_{M,a,B}\le B,\qquad P_{M,a,B}(1)=M^B.
$$

For completeness, expand the sequence as
$\sum_{r=0}^{B}\Delta^rf(0)\binom jr$. The generating series of
$\binom jr$ is $y^r/(1-y)^{r+1}$. Multiplying by $(1-y)^{B+1}$
and evaluating at one leaves only $\Delta^Bf(0)=M^B$. The last
equality follows from the leading coefficient $M^B/B!$ over the
rationals. The resulting identity is integral before reduction; it
does not invert $B!$ modulo $N$.

Thus every public unit stride preserves the same exact pole order.
For a nonunit stride, a gcd supplies a factor only if
$1<\gcd(M,N)<N$. The case $N\mid M$ does not itself supply a factor
and can allow the pole order to fall. It is not excluded by the unit
argument. Acquiring an $M$-way section in that case, including its
requested residue and constant term, remains paid work; an unevaluated
section is not a shortcut to its hidden scalar.

There is an actual positive collapse at this excluded stride. On the
thin band $p\le B<\min(2p,q)$ for $N=pq$, choose $M=N$ and
$a=N-1-B$. The resulting sequence is

$$
\binom{N(j+1)-1}{B}=(-1)^B(1-q(j+1))\pmod N,
$$

so its denominator reduces to $(1-y)^2$. The
[singular-stride note](semiprime-singular-stride.md) gives the exact
numerator and recurrence. This is genuine affine closure; acquiring
its initial value or slope still acquires the factor. The unit-stride
pole argument does not exclude this construction.

## 5. The remaining constructive target

The binary method has no illegal division and no missing coefficient
identity. Its unresolved step is an acquired representation closed
under the two explicit maps $T_0,T_1$, together with an efficient final
constant-term readout. It may exploit the actual numerator family,
return a verified proper factor on a nonunit branch, or have a bounded
joint mean cost under the
[proved public cutoff distribution](binomial-public-cutoff-density.md).
The general pole calculation neither supplies nor rules out such an
invariant. Merely preserving a power denominator or an affine
subsequence descriptor does not complete the contraction.

[BinomialCartierNumerator.lean](../formalization/Wimmelbilder/BinomialCartierNumerator.lean)
checks the actual finite polynomial parity section, its evaluation
identity, and the unit/no-linear-cancellation invariant along every
Boolean section path. Its
[scope note](binomial-cartier-numerator-formalization.md) separates these
six statements from the formal-series, degree, stride and acquisition
claims above.
