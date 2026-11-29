# A quotient-discriminant filter and an acquired modulus-squared lift

For the interior natural complementary labels, the paired-helper
equations force a stronger condition than the previously acquired
resultant test. Remove the fixed root at zero from $F_t-1$.
The discriminant of the resulting monic polynomial must be divisible
by $N^2$. Two ordinary discriminant computations then acquire every
completion class modulo $N^2$ that can pass this necessary test.

The computation either returns a proper factor of $N$, rejects the
whole paired-helper menu, or retains one or all lifts of the original
completion residue. It does not infer how frequently those outcomes
occur under the conic source or that a retained lift supplies a helper.

## 1. The actual interior input

Use the repaired, wheel, or prime-filtered interleaved source with
$k\ge3$, $s=2k$, and an interior natural complementary label:
odd $1\le r\le s-1$, including its exchange. Write

$$
 H(Y)=\prod_{i=1}^s(Y^2+C_iY-1),\qquad
 F_t(Y)=Y(Y+t)H(Y)+P_e(Y),
$$

where $P_e\in\mathbb Z[Y]$, $\deg P_e\le2s$ and $P_e(0)=1$.
The degree $D=2s+2$ and the leading and constant coefficients of
$F_t$ are fixed. Its acquired modular-root condition specifies

$$
 t\equiv\bar t:=-1-P_e(1)H(1)^{-1}\pmod N,
                         \qquad 0\le\bar t<N.
$$

Here $H(1)=\prod_i C_i$ is a unit modulo $N$ by the actual
source gates. All these quantities are public.

The [integer-range theorem](paired-helper-integer-range.md) proves
that any paired-helper solution

$$
                         F_t(-j)=F_t(-j-N)=1
$$

has $j>\ell/2$, where $\ell=\min_i C_i>2(N+1)$.
In particular $j$ and $j+N$ are both nonzero. That theorem uses
the actual low-block exponent $1\le e\le k$; its argument does
not apply to the endpoint with exponent zero.

The present discriminant implication only needs $j\ne0,-N$.
Thus it can also be used on another acquired label after those
two exceptional candidates have been handled separately. No
unproved range restriction is imposed on the zero-exponent endpoint.

## 2. Removing the fixed root gives a square-modulus condition

Define the literal integer polynomial

$$
 Q_t(Y)=\frac{F_t(Y)-1}{Y}
       =(Y+t)H(Y)+\frac{P_e(Y)-1}{Y}.
$$

The divisions are exact in $\mathbb Z[Y]$. The polynomial is
monic of degree $d=D-1=2s+1$.

For a paired solution with $j\ne0,-N$, integer evaluation gives
$Q_t(-j)=Q_t(-j-N)=0$. The two distinct monic linear factors
can be divided out successively over $\mathbb Z$, so

$$
                  Q_t(Y)=(Y+j)(Y+j+N)S_t(Y)
$$

for a monic $S_t\in\mathbb Z[Y]$. This is an actual integer
factorization; it does not merely identify two coincident roots
modulo a prime.

Put $\mathcal D(t)=\mathrm{Disc}_Y(Q_t)$. The discriminant
product identity yields

$$
 \mathcal D(t)
  =N^2\,\mathrm{Disc}(S_t)\,
       \mathrm{Res}\bigl((Y+j)(Y+j+N),S_t\bigr)^2.
$$

Indeed the discriminant of $(Y+j)(Y+j+N)$ is exactly $N^2$.
The identity includes repeated factors, in which case either side
can be zero. Consequently

$$
                         N^2\mid\mathcal D(t).
$$

The earlier [paired-helper filter](translated-completion-helper.md)
used the resultant of $F_t-1$ and its derivative. Its discriminant
satisfies the exact relation

$$
                \mathrm{Disc}(F_t-1)=Q_t(0)^2\mathcal D(t).
$$

For an interior label,

$$
                       Q_t(0)=F_t'(0)=t-\sum_i C_i.
$$

Thus the new condition removes a possible collision with the fixed
root at zero which, by itself, does not give the two nonzero
integer translates. It is a logically stronger necessary condition;
no assertion that it is strictly stronger on every supplied label
is needed.

## 3. The exact lift equation

All coefficients of $Q_t$ are affine functions of $t$.
The ordinary universal discriminant polynomial therefore gives

$$
                 \mathcal D(T)\in\mathbb Z[T],\qquad
                         \deg\mathcal D\le2d-2.
$$

The zero polynomial is permitted. The degree bound follows from
the discriminant's total coefficient degree $2d-2$; it is not a
nonvanishing assertion about the supplied source.

First compute

$$
                  d_0=\mathcal D(\bar t),\qquad
                         g_0=\gcd(d_0,N).
$$

If $g_0=1$, no paired solution exists. If $1<g_0<N$, the
algorithm has acquired a proper factor. Otherwise $g_0=N$,
and the exact quotient $c=d_0/N$ is an integer.

For an arbitrary integer lift $t=\bar t+Nu$, integer Taylor
expansion gives

$$
 \mathcal D(\bar t+Nu)
       \equiv d_0+Nu\,\mathcal D'(\bar t)\pmod{N^2}.
$$

The derivative here is with respect to the completion parameter,
not the field variable $Y$. Therefore the square-modulus
condition is exactly the linear congruence

$$
                        c+u\,\mathcal D'(\bar t)\equiv0\pmod N.
$$

There is no need to expand the full parameter polynomial.
Compute a second ordinary discriminant

$$
                d_+=\mathcal D(\bar t+N),\qquad
                         q=\frac{d_+-d_0}{N}.
$$

The numerator is divisible by $N$, and the same integer Taylor
identity proves $q\equiv\mathcal D'(\bar t)\pmod N$. Thus
two explicit monic polynomials and their discriminants acquire the
complete lift equation

$$
                              c+uq\equiv0\pmod N.
$$

Set $g_1=\gcd(q,N)$.

- If $g_1=1$, acquire $q^{-1}\pmod N$ and put
  $u_0\equiv-cq^{-1}\pmod N$. The only retained completion
  class is $t\equiv\bar t+Nu_0\pmod{N^2}$.
- If $1<g_1<N$, return this proper factor.
- If $g_1=N$, the condition is independent of $u$. If
  $N\nmid c$, the paired menu is empty. If $N\mid c$,
  every lift of $t\equiv\bar t\pmod N$ passes this
  particular necessary test.

In the rejecting subcase $N\nmid c$, computing $\gcd(c,N)$
may additionally yield a proper factor. This is optional; rejection
already follows from the failed congruence.

These cases are exhaustive without knowing the factorization of
$N$. The remaining one-class or all-class outcome is complete
for the necessary condition $N^2\mid\mathcal D(t)$, and
therefore retains every actual paired solution. It does not acquire
such a solution by itself.

## 4. Complete costs and use with the finite helper menu

The two parameters $\bar t,\bar t+N$ have $O(n)$ bits.
The polynomials $Q_{\bar t}$ and $Q_{\bar t+N}$ have degree
$d=2s+1$ and polynomial coefficient bit length in the expanded
input. Since they are monic, each discriminant is a signed
Sylvester determinant with no division by an unknown leading
coefficient. Ordinary exact determinant algorithms, integer division,
gcd and modular inversion give polynomial bit cost. Determinant
height bounds also give polynomial bit length for $d_0,d_+,q$.

If desired, the full parameter polynomial can be acquired by
determinants over $\mathbb Z[T]$ or degree-bounded exact
evaluation and interpolation. The two-evaluation algorithm above
does not require that additional expansion.

After this prefilter, the existing nonzero eliminant $G_{1,1}$
still acquires every integer shift $j$ and its unique rational
completion parameter. Test the integer parameter against the
retained class modulo $N^2$, then verify both literal unit
equations, helper independence and the actual signature or
generated-rank condition. No integer-parameter scan is introduced.

For a numerical exponent cap $E$, the previously acquired signed
label menu and expanded compiler make all these extra tests
polynomial in $n,k,E$. Their costs include failed residue gates
and every label examined. The construction does not price a large
binary exponent as if its expanded polynomial were short.

All filters depend only on public coefficients and public integer
parameters. They preserve the complete conditional private-root
fibers, and do not refresh private roots when the same batch is
reused.

## 5. What this says about the source event

The original resultant vanishing modulo $N$ is not, by itself,
the full paired-unit event. On the interior branch there is a
sharper quotient discriminant, and a first-order congruence
acquires every possible completion lift modulo $N^2$.
The derivative-unit case leaves just one such class.

The completion parameter is recovered from the actual eliminant,
however; it is not an independently uniform lift. Neither a
factor of $1/N$ in the admission probability nor a positive
frequency of any gcd outcome follows from the number of retained
classes. The conic source also does not make the discriminant
coefficients independent or uniformly random. No such law is
assumed here.

For these natural complementary labels, the
[real-root profile](paired-helper-signature-profile.md) separately
excludes the two-helper sufficient field-signature test. The present
filter does not reopen that branch. It remains a necessary filter
for a larger exact-$N$ stack containing the same first pair, or
for a directly measured smaller rank of the supplied subgroup.

The result is an actual polynomial-cost refinement of the
necessary source condition. A useful fixed-input bound for its
outcomes, or a construction meeting an unexcluded subsequent
readout condition, remains unproved.
