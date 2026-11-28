# Known offset values and the remaining singular-section parameter

This working analysis tests whether nearby public offsets initialize the
[affine singular section](semiprime-singular-stride.md). They provide
cheap initial coefficients and exact shared recurrences, but the stated
relations leave the slope free. This is a limitation of these particular
boundary conditions, not a complexity lower bound or an exclusion of
other initialization methods. No numerical computation is reported.

Let $N=pq$ with distinct odd primes $p<q$, and suppose
$p\le B<\min(2p,q)$. Work in $R=\mathbb Z/N\mathbb Z$ and define,
for integers $a,j\ge0$,

$$
                    F_a(j)=\binom{Nj+B+a}{B}\pmod N.
$$

This is the stride-$N$, offset-$a$ section of $(1-y)^{-(B+1)}$.
The target section has offset $a_*=N-1-B$.

## 1. Exact propagation from the cheap offsets

The natural-number binomial recurrence gives

$$
 (Nj+a+1)\binom{Nj+B+a+1}{B}
       =(Nj+B+a+1)\binom{Nj+B+a}{B}.
$$

Reducing modulo $N$ therefore yields the shared relation

$$
                  (a+1)F_{a+1}(j)=(B+a+1)F_a(j).
$$

At offset zero, exactly one denominator in
$\prod_{i=1}^{B}(Nj+i)/i$ is nonunit. Cancelling that integer factor
at $i=p$ and reducing every other unit ratio gives

$$
                              F_0(j)=1+jq.
$$

For every $0\le a<p$, all denominators $1,\ldots,a$ are units in
$R$. Induction through the offset recurrence now proves

$$
 \boxed{\qquad
 F_a(j)=c_a(1+jq),\qquad
 c_a=\binom{B+a}{a}\pmod N.
 \qquad}
$$

In particular $F_a(0)=c_a$ is a genuine known boundary value with a
small lower binomial index. For a public range $0\le a\le A<p$, all
$c_a$ can be acquired in $O(A\,\mathrm{poly}(n))$ bit work using
$c_0=1$ and the displayed recurrence, where
$n=\mathrm{bitlength}(N)$. The evaluator tests each denominator's gcd
before inversion. If $A$ is polynomial in $n$ and $p\le A$, scanning
these same denominators already discovers a factor; the unresolved case
is $A<p$. The algorithm does not need to know $p$ to perform its unit
tests.

Numerator gcd tests can also discover a factor in the short interval
$B+1,\ldots,B+A$. These are additional direct divisor tests, not a
readout inferred from the recurrence. If no such factor is found, the
$c_a$ are units and normalizing any acquired slope by $c_a$ would give
$q$; that normalization still requires the slope to be acquired first.

## 2. The known data do not determine the slope

For every $\lambda\in R$, the family

$$
                         G_a(j)=c_a(1+\lambda j),
                         \qquad 0\le a\le A,
$$

has all the same known initial values $G_a(0)=c_a$, obeys

$$
 (a+1)G_{a+1}(j)=(B+a+1)G_a(j)\quad(a<A),
 \qquad \Delta_j^2G_a=0,
$$

and even satisfies $G_a(N)=c_a$. Thus those initial values, offset
relations, second-difference equations and the additional public
$N$-step values do not distinguish any two slopes. The actual binomial
family selects $\lambda=q$, but that selection is extra arithmetic
information. The counterfamily is not asserted to consist of actual
binomial sections for arbitrary $\lambda$.

This also explains why knowing more cheap offsets does not by itself
normalize the parameter. Their full sections are known scalar multiples
of one affine sequence, rather than independently initialized sequences.

## 3. The nearby known zero gives a degenerate equation

There is a second tempting public boundary. At $a_*+1=N-B$,

$$
                  F_{a_*+1}(j)=\binom{N(j+1)}{B}.
$$

If $B=p$, the public gcd of $B$ and $N$ already gives a factor. Otherwise
$B$ is a unit modulo $N$ on the thin-band promise. The identity
$B\binom{N(j+1)}B=N(j+1)\binom{N(j+1)-1}{B-1}$ then proves
$F_{a_*+1}(j)=0$ for every $j$.

However, the offset equation linking this known zero to the target is
exactly

$$
                       (N-B)\,0=N\,F_{a_*}(j)=0
                       \quad\text{in }R.
$$

It supplies no target value. Dividing by its zero coefficient would
discard the missing information. This is an exact degeneracy at the
proposed boundary, not a lower bound on other algorithms or on further
relations. A successful initializer must supply a constraint beyond
these known offsets and recurrences, or acquire the target value or a
proper factor directly.
