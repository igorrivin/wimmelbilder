# Normalized traces for the singular binomial section

Let $N=pq$ with distinct odd primes $p<q$, and assume

$$
p\le B<\min(2p,q),\qquad d=B+1,\qquad \sigma=(-1)^B.
$$

The public stride-$N$ section has the [proved affine form](semiprime-singular-stride.md)

$$
S(x)=\sum_{t\ge1}\binom{Nt-1}{B}x^{t-1}
=\sigma\frac{(1-q)-x}{(1-x)^2}\pmod N.
$$

Here is an exact trace realization, including the precision needed for division by $N$. It yields a public constant-point trace readout, but no polynomial acquisition algorithm. No numerical computation is asserted.

## 1. The filter as an integral finite-free trace

Use the rank-$N$ algebra

$$
\mathcal A=\mathbb Z[[x]][z]/(z^N-x)
$$

with basis $1,z,\ldots,z^{N-1}$. Multiplication by $z$ is the cyclic shift with wrap factor $x$, so

$$
\mathrm{Tr}(z^m)=
\begin{cases}
N x^{m/N},&N\mid m,\\
0,&N\nmid m.
\end{cases}
$$

Also $(1-z)^{-1}=(1+z+\cdots+z^{N-1})/(1-x)$, a valid inverse since $1-x$ is a formal-series unit. Put $w=z/(1-z)$. Expansion gives the integral identity

$$
\boxed{\quad
\mathrm{Tr}(w^d)
=N\sum_{t\ge1}\binom{Nt-1}{B}x^t
=NxS(x).
\quad}
$$

Indeed $w^d=\sum_{m\ge d}\binom{m-1}{d-1}z^m$, and $1\le d\le N$ makes the surviving multiples $m=Nt$ exactly those with $t\ge1$. Coefficientwise only finitely many terms contribute. Over a characteristic-zero splitting extension, this is the usual sum over $z=\zeta x^{1/N}$; the finite-free calculation proves it without acquiring roots of unity or dividing by $N$ in a residue ring.

Every coefficient of the ordinary trace is divisible by $N$. Reducing that trace modulo $N$ therefore gives zero and loses the desired section. If the trace is instead acquired modulo $N^2$, each canonical coefficient residue is divisible by $N$ as an integer. Integer division then recovers its quotient modulo $N$. Exactly this one extra factor of precision suffices; an inverse of $N$ is neither available nor used.

There is an alternative when the integral model is retained. For $r=\sum_{j=0}^{N-1}r_jz^j$, define $\lambda(r)=r_0$. Then

$$
\mathrm{Tr}(r)=N\lambda(r).
$$

Thus $\lambda$ is an integral normalized-trace functional that may be reduced directly modulo $N$. It cannot be reconstructed from the ordinary trace modulo $N$, which is zero, but it avoids the $N^2$ lift if its coefficient readout is acquired directly. The lift is a precision solution, not an unconditional requirement for every representation.

## 2. A public specialization with only unit inverses

These traces are rational functions in $x$ with denominators powers of $1-x$. Clearing those denominators permits specialization at any point where $1-x$ is a unit. Choose the public integer $x=2$ and work in

$$
\mathcal A_2=\mathbb Z[z]/(z^N-2).
$$

Now $(1-z)^{-1}=-(1+z+\cdots+z^{N-1})$ is integral. In the power basis,

$$
w=-2-z-\cdots-z^{N-1}.
$$

Let $\tau_B=\mathrm{Tr}_{\mathcal A_2}(w^{B+1})\in\mathbb Z$. The thin-band section identity gives

$$
\boxed{\quad
\tau_B/N\equiv-2\sigma(1+q)\pmod N,
\qquad
\gcd(\tau_B/N+2\sigma,N)=q.
\quad}
$$

For a residue-based implementation, acquire $r=\tau_B\bmod N^2$ in $[0,N^2)$, form the integer $h=r/N$, and compute $\gcd(h+2\sigma,N)$. The true divisibility of the trace guarantees that $h$ is an integer and is congruent to $\tau_B/N$ modulo $N$. The resulting gcd is the proper factor $q$. Alternatively, directly acquire

$$
h=\lambda\bigl((-2-z-\cdots-z^{N-1})^{B+1}\bigr)
\quad\text{in }(\mathbb Z/N\mathbb Z)[z]/(z^N-2)
$$

and use the same gcd. Both are exact public factor-or-value interfaces. Neither assumes the factor when forming the algebra, the element $w$, or the trace request.

## 3. The short resolvent retains a coefficient query

The norm is explicit. If $W$ denotes multiplication by $w$, then

$$
\det(I-uW)=\frac{1-x(1+u)^N}{1-x}.
$$

This follows from $I-uW=(I-(1+u)Z)(I-Z)^{-1}$ and
$\det(I-cZ)=1-c^Nx$, where $Z$ is multiplication by $z$. The determinant has constant term one in $u$, so its formal reciprocal is legal. Its logarithmic derivative gives an identity over the integers:

$$
\sum_{d\ge1}\mathrm{Tr}(W^d)u^d
=-u\frac{\partial_u\det(I-uW)}{\det(I-uW)}
=\frac{Nxu(1+u)^{N-1}}{1-x(1+u)^N}.
$$

The factor $N$ can be cancelled over the integral formal-series ring before reduction. Thus the normalized trace has a short rational generating description. But its requested power trace is still the coefficient of $u^{B+1}$ of that description. After taking this $u^{B+1}$ coefficient, its coefficient of $x$ is already $\binom{N-1}{B}$. At the public point $x=2$, the determinant is simply $2(1+u)^N-1$; computing it as a short power expression does not acquire its high-index logarithmic-derivative coefficient.

The degree-two denominator in the thin-band identity is in the **stride variable $x$**, after the power index $d=B+1$ has been fixed. It does not supply a low-order recurrence in the power exponent $d$ with acquired initial values. Its unknown numerator still contains $q$. Replacing a root sum by the determinant or resolvent therefore preserves the scalar request rather than evaluating it for free.

## 4. The full power sequence has exact recurrence order $N$

There is an exact limitation specific to this trace realization. At $x=2$, let $h_d=\lambda(w^d)\pmod N$ for every $d\ge0$, including $h_0=1$. Adding the constant term to the normalized logarithmic derivative gives

$$
H(u)=\sum_{d\ge0}h_du^d
=\frac{1-2(1+u)^{N-1}}{1-2(1+u)^N}.
$$

Put $y=1+u$, $m=N-1$, and

$$
A=1-2y^m,\qquad D=1-2y^{m+1},\qquad
S_m=\sum_{i=0}^{m-1}y^i.
$$

Using $(y-1)S_m=y^m-1$ gives the explicit integer polynomial identity

$$
\boxed{\quad (-1-2yS_m)A+2S_mD=1.\quad}
$$

Thus the numerator and denominator generate the unit ideal even over the composite ring $R=\mathbb Z/N\mathbb Z$. As polynomials in $u$, $D$ has degree $N$, constant term $-1$, and unit leading coefficient $-2$.

Suppose a normalized constant-coefficient linear recurrence of order $r$ holds for this **whole power sequence**, possibly only after a finite initial segment. Its recurrence polynomial $Q(u)$ has constant term one and degree at most $r$, and $QH=P$ for some polynomial $P$. Hence $QA=PD$. The displayed Bezout identity then implies $D\mid Q$ over $R[u]$. Since the leading coefficient of $D$ is a unit, every nonzero multiple of $D$ has degree at least $N$. Therefore $r\ge N$. Conversely, $DH=A$ supplies a normalized recurrence of order $N$ after multiplying by $-1$. The exact minimal order is $N$, also after reduction modulo either odd prime factor.

In particular a fixed linear realization $h_d=a^{\mathsf T}T^db$ on $r$ free coordinates over $R$ needs $r\ge N$: the characteristic polynomial of $T$ would otherwise give a smaller normalized recurrence. This concerns a single state transition representing all power indices. It is not a lower bound for one requested trace, nonlinear compressed descriptions, or an algorithm restricted to the thin-band promise. Indeed within that promised window the earlier formula already has the local form $h_d=2(-1)^d(1+q)$, with one unknown amplitude. Nor does this order-$N$ result contradict the degree-two denominator in the different stride variable $x$.

Changing the public specialization does not lower this all-power order when both $c$ and $1-c$ are units. In the algebra $R[z]/(z^N-c)$ the generating function has numerator $A_c=1-cy^m$ and denominator $D_c=1-cy^{m+1}$. The more general identity

$$
(1+cyS_m)A_c-cS_mD_c=1-c
$$

makes them comaximal, and the leading coefficient $-c$ of $D_c$ is a unit. The same recurrence argument therefore gives exact order $N$. This legal specialization still has the thin-band factor signal

$$
\frac{c}{1-c}-\sigma\lambda(w^d)
=q\frac{c}{(1-c)^2}\pmod N,
$$

whose gcd with $N$ is $q$. The sign normalization is necessary. Thus varying a legal public $c$ preserves the readout and this all-power recurrence obstruction; it does not settle the acquisition cost of a particular trace.

## 5. Explicit cost and the remaining compression target

[CyclicTraceNormalization.lean](../formalization/Wimmelbilder/CyclicTraceNormalization.lean)
checks the actual coefficient-matrix diagonal sum, its vanishing modulo
$N$, the natural residue-division rule and both geometric-sum
certificates. Its [scope note](cyclic-trace-normalization-formalization.md)
separates these eight statements from the ordinary power-trace,
resolvent, factor-readout and minimal-recurrence arguments here.

A direct implementation can store $N$ coefficients modulo $N$ and binary-power $w$ in the quotient by $z^N-2$. Reduction folds each term $z^{N+j}$ to $2z^j$ and uses no division. If $\mathcal M_N(N)$ is a paid length-$O(N)$ polynomial multiplication bound modulo $N$, this costs

$$
O\bigl(\mathcal M_N(N)\log(B+2)+N\,\mathrm{poly}(\log N)\bigr)
$$

bit operations, with degree-sized retained data. Kronecker packing and fast integer multiplication give a coarser $\widetilde O(N\log N\log(B+2))$ bound and comparable coefficient storage up to logarithmic factors. Performing the ordinary-trace calculation modulo $N^2$ changes coefficient precision only by a constant factor. These are bounds for the explicit quotient-algebra method, not lower bounds for a compressed trace algorithm; they are worse than the [classical factorial-block baseline](binomial-factorial-block-acquisition.md).

The remaining constructive theorem would acquire this particular normalized trace or constant coefficient, or its proper-gcd event, without manufacturing the rank-$N$ algebra data. The exact norm, legal denominator inverses, extra-modulus precision and small reduced section denominator remove possible correctness gaps. They do not yet bound the work of that acquired readout. Any proposed smaller representation must explain how it obtains the factor-dependent numerator, rather than supplying it as an initial condition.
