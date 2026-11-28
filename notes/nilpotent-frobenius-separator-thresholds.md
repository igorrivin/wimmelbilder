# Exact thresholds for two nilpotent factor separators

The dyadic mask-product construction uses a known smooth unit group and
a logarithmic expansion that terminates at polynomial degree. The two
constructions below do not transfer that degree bound to an unknown odd
semiprime. They have exact separating coefficients, but those coefficients
can occur at exponentially large degree. This is an ordinary algebraic
statement, not an impossibility result for AKS-style quotients, compressed
operators or factoring. No numerical experiment is reported.

Let $N=pq$, with distinct odd primes $p<q$.

## 1. Binomial power in a truncated nilpotent ring

Put

$$
                         f_N(T)=(1+T)^N-1.
$$

Modulo $p$, Frobenius gives

$$
               f_N(T)=(1+T^p)^q-1=qT^p+\text{higher terms}.
$$

The leading coefficient is nonzero modulo $p$. Modulo $q$ the first
nonzero term is $pT^q$. Hence the two exact orders at zero are $p$ and
$q$ respectively. In particular, for every $d\le p$,

$$
       (1+T)^N=1\quad\text{in }(\mathbb Z/N\mathbb Z)[T]/(T^d).
$$

This can also be seen directly: for $1\le j<p$, $j!$ is invertible
modulo $N$, and the binomial numerator contains the factor $N$. At
degree $p$, the coefficient is nonzero modulo $p$ and zero modulo $q$,
so

$$
                         \gcd\!\left(\binom Np,N\right)=q.
$$

There is an exact finite-rank version. Over either prime field, if
$f=T^r u$ with $u(0)\ne0$, multiplication by $u$ is invertible on
$\mathbb F_\ell[T]/(T^d)$. Multiplication by $T^r$ has rank
$\max(d-r,0)$. Therefore multiplication by $f_N$ has ranks

$$
             \max(d-p,0)\pmod p,
             \qquad \max(d-q,0)\pmod q.
$$

They differ exactly when $d>p$. Thus an explicitly represented
polynomial-degree nilpotent operator has no binomial rank separation
when both factors exceed that degree. If $d>p$, trial division through
$d-1$ already reaches the smaller factor. This statement concerns this
operator; it does not claim that every matrix over the same coefficient
ring has equal ranks.

There is also a precise statement for nilpotent perturbations of another
quotient. In any commutative $\mathbb Z/N\mathbb Z$-algebra, if
$z^d=0$ and $d\le p$, then

$$
                              (x+z)^N=x^N.
$$

In the binomial expansion, coefficients of the positive powers below
$d$ vanish modulo $N$, and every power at least $d$ vanishes by
nilpotence. Thus if an ideal $I$ satisfies $I^d=0$ with $d\le p$, the
$N$-th-power map is constant on each additive coset of $I$. This concerns
the effect of the nilpotent perturbation itself; it does not discard the
information in the quotient algebra or assert equality of all its rank
invariants. In particular $(1+z)^N=1$ under the same nilpotence bound.

## 2. The full residue product has the same degree obstacle

Consider the formal product

$$
                     P_N(T)=\prod_{x=0}^{N-1}(1+xT).
$$

Each residue modulo $p$ occurs exactly $q$ times. The finite-field
identity $\prod_{a\in\mathbb F_p}(1+aT)=1-T^{p-1}$ consequently gives

$$
                  P_N(T)=(1-T^{p-1})^q\pmod p,
                  \qquad
                  P_N(T)=(1-T^{q-1})^p\pmod q.
$$

The first nonzero coefficient of $P_N-1$ has degree $p-1$ modulo $p$
and degree $q-1$ modulo $q$. The coefficient of $T^{p-1}$ therefore
has gcd $q$ with $N$. But every lower positive-degree coefficient is
zero modulo $N$. Low-degree power-sum or logarithmic acquisition does
not reveal this separator before that threshold. Inverting a denominator
that shares a factor with $N$ would itself reveal a factor, but reaching
the first such denominator requires degree at least $p$ in the direct
truncated expansion.

For completeness, multiplication by $P_N-1$ in dimension $d$ has the
prime-field ranks

$$
            \max(d-p+1,0)\pmod p,
            \qquad \max(d-q+1,0)\pmod q.
$$

The formula describes the complete formal product. It does not provide
a polynomial-time construction of its exponential-degree coefficient
array or of a small circuit for that whole product.

## 3. Compressed operators remain a separate acquisition question

The degree threshold is not an execution-time lower bound.
$f_N=(1+T)^N-1$ already has a circuit with $O(\log N)$ squaring and
multiplication gates. A method that reads its relevant rank, valuation
or a separating nonunit certificate from that compressed description
could avoid expanding $p$ coefficients. Such a method is not supplied
by the truncation identities.

In fact the first nonzero coefficient index of $f_N$ over
$\mathbb Z/N\mathbb Z$ is exactly $p$. Reading that index in polynomial
time from this circuit would directly factor $N$. The corresponding
index for $P_N-1$ is $p-1$, but an efficiently acquired compressed
description of that product would also have to be supplied. These are
precise readout targets, not algorithms already obtained from short
descriptions.

Quotients such as $T^r-1$ are not covered by this nilpotent argument.
High degrees can wrap there; their behavior must be analyzed separately.
An actual factor-separating rank or gcd theorem for a publicly acquired
small quotient would be a different positive route. The present result
only prevents the small-degree nilpotent truncation, or unacquired
exponential-degree residue product, from being called that theorem.

[SemiprimeBinomialThreshold.lean](../formalization/Wimmelbilder/SemiprimeBinomialThreshold.lean)
checks actual low binomial divisibility, the whole finite zero jet, and
the nilpotent perturbation and unit-power identities in a general
commutative semiring annihilated by $N$. Its
[scope note](semiprime-binomial-threshold-formalization.md) separates those
five checked statements from the ordinary first-separator, rank,
residue-product and acquisition conclusions above.
