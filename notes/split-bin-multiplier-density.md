# Split prime bins from a public random multiplier

This note proves the multiplier and target-density part of the proposed
class-group relation algorithm. The multiplier is actually generated with
its factorization, every split-bin population is tested, and all preparation
is charged. The [raw ideal-class source](raw-ideal-class-source.md) is a
separate input: its sampler and ambiguous-class readout are not proved here.
Combined with that source and the [paid sparse kernel](sparse-square-relation-kernel.md),
the calculation below gives the coefficient $1+o(1)$ in
$\sqrt{\log N\log\log N}$. It is an ordinary proof, not an implementation,
a new factoring record, or a Lean complexity theorem.

Let $N$ be a product of two distinct odd primes, after elementary
preprocessing. Put $n=\mathrm{bitlength}(N)$ and
$t_N=\sqrt{\log N\log\log N}$; logarithms in asymptotic formulas are natural.
The actual parameter construction below uses integers only.

## 1. A fixed bin count and the actual discriminant cutoff

For an integer $a\ge2$, write $\lambda(a)$ for the least integer $r$ with
$2^r\ge a$. Define

$$
 m=\lceil n/2\rceil,\qquad r=\lambda(\max(2,m)),\qquad
 J=\max\left(1,\left\lfloor\sqrt{\left\lfloor m/(2r)\right\rfloor}\right\rfloor\right),
$$

$$
 e=\left\lceil\sqrt{n\lambda(\max(2,n))}\right\rceil,
 \qquad L=2^{10e},\qquad R=256=2^8.
$$

The bin count $J$ is fixed from $N$, before the multiplier is drawn. For
an odd squarefree $c\le L$ coprime to $N$, use the fundamental discriminant

$$
 D(c)=\begin{cases}-cN,&cN\equiv3\pmod4,\\-4cN,&cN\equiv1\pmod4,
 \end{cases}
 \qquad \Delta=|D(c)|,\qquad
 H(c)=\left\lfloor\frac{\sqrt\Delta}{4}\right\rfloor.
$$

The norm cutoff uses this **actual** discriminant. Replacing it by a
cutoff based only on $N$ would lose a factor comparable to $\sqrt c$ in
the later raw acceptance calculation.

For $H\ge2$, define

$$
 A(H)=(H-1)R^{J(J-1)},\qquad
 b(H)=\left\lfloor\frac{\lfloor\log_2 A(H)\rfloor}{2J}\right\rfloor,
 \qquad Y(H)=2^{b(H)}.
$$

Here $\lfloor\log_2 A\rfloor=\mathrm{bitlength}(A)-1$. Thus $Y$ is the
largest power of two not exceeding $A(H)^{1/(2J)}$, and

$$
 Y^{2J}R^{-J(J-1)}\le H-1.
$$

Every square root or logarithm used by the algorithm above is an integer
square root, ceiling square root, or bitlength operation.

## 2. One public grid and finite fallback guards

Before drawing $c$, form

$$
 H_- =\left\lfloor\frac{\sqrt N}{4}\right\rfloor,\qquad
 H_+ =\left\lfloor\frac{\sqrt{4NL}}4\right\rfloor,\qquad
 b_-=b(H_-),\quad b_+=b(H_+),\quad u=b_--8J.
$$

First require $L<N$, $H_-\ge2$, $u\ge2$, and $Y_{\max}=2^{b_+}<N$.
If an earlier quantity is undefined or a guard fails, use trial division.
The estimates in Section 7 show that only finitely many inputs take a
fallback branch.

For each integer

$$
 b_--8(J-1)\le a\le b_+,
$$

construct the actual grid bin

$$
 \mathcal G_a=\{\ell\text{ prime}:2^{a-8}<\ell\le2^a\},
 \qquad h_a=|\mathcal G_a|.
$$

Let $B_{\rm grid}$ be the number of these bins and set
$x_{\min}=2^u$. Every grid prime exceeds $x_{\min}$ and is at most
$Y_{\max}$. Sieve to $Y_{\max}$, construct the bins, and test the primes'
gcds with $N$. A nonunit prime returns a proper factor immediately.
Otherwise all primes used in the character estimates below are units
modulo $N$.

The following additional guards are exact rational or integer tests:

$$
 Z_0=\left\lfloor\frac{10e}{u}\right\rfloor,
 \qquad h_a\ge\max(1,4Z_0)\quad\text{for every grid bin},
$$

$$
 \mathcal E=16\sum_a\frac1{h_a}
       +16B_{\rm grid}\frac{Y_{\max}^2}{L}\le\frac1{18}.
$$

Use trial division if one fails. These tests require no square-class
oracle or unknown prime factor. Their rational numerators and denominators
have polynomial bit length.

For any accepted $c$, $H_-\le H(c)\le H_+$ and
$b_-\le b(H(c))\le b_+$. Its actual bins

$$
 \mathcal F_j(c)=\{\ell\in\mathcal G_{b(H(c))-8j}:
                  (D(c)/\ell)=1\},\qquad 0\le j<J,
$$

are exact members of the precomputed grid, not approximating intervals.
They are disjoint, including their endpoints. The symbol is the ordinary
Legendre symbol at the known odd prime $\ell$.

## 3. Elementary simultaneous split-prime density

Temporarily choose $c$ uniformly from all integers $1\le c\le L$.
For a grid bin define

$$
 S_a(c)=\sum_{\ell\in\mathcal G_a}(-N/\ell)(c/\ell).
$$

For distinct grid primes $\ell_1,\ell_2$, the product character has
period $\ell_1\ell_2$ and sum zero over a complete period. Its values
have absolute value at most one. Splitting $[1,L]$ into complete periods
and one remainder gives

$$
 \left|\mathbb E_c
    [(-N/\ell_1)(c/\ell_1)(-N/\ell_2)(c/\ell_2)]\right|
 \le\frac{\ell_1\ell_2}{L}.
$$

The diagonal terms are at most one. Hence the actual second moment obeys

$$
 \mathbb E_c S_a(c)^2
 \le h_a+h_a(h_a-1)\frac{Y_{\max}^2}{L},
 \qquad
 \Pr(|S_a(c)|>h_a/4)
 \le\frac{16}{h_a}+16\frac{Y_{\max}^2}{L}.
$$

Zero character values are also controlled, rather than treated as signs.
If $z$ distinct grid primes divide $c$, then $c\ge2^{uz}$, so
$z\le Z_0$ because $c\le2^{10e}$. In a bin, write $z_a$ for the zero
count and $s_a$ for the count of $+1$ values. Then

$$
                  2s_a=h_a-z_a+S_a.
$$

The guards imply $z_a\le h_a/4$. Thus $s_a<h_a/4$ implies
$S_a<-h_a/4$. A union bound, including any overlaps between grid bins,
shows that every grid bin has at least one quarter split primes with
probability at least $1-\mathcal E\ge17/18$.

For odd squarefree $c$ coprime to $N$, the symbols just used equal
$(D(c)/\ell)$: multiplying the discriminant by four does not change
the Legendre symbol at an odd prime. Zero values are precisely the
ramified grid primes dividing $c$; they never enter the selected base.

## 4. Constant-mean, fully tested multiplier acquisition

The power $L$ is even, so exactly half of its integers are odd. An odd
integer that is not squarefree is divisible by the square of an odd
prime. The elementary bound

$$
 \sum_{j\ge1}\frac1{(2j+1)^2}
 \le\frac19+\int_1^\infty\frac{dx}{(2x+1)^2}
 =\frac5{18}
$$

therefore gives
$\Pr(c\text{ is odd and squarefree})\ge1/2-5/18=2/9$.
This uses only $\lfloor L/d^2\rfloor/L\le1/d^2$ and a union bound.
No independence from the split-prime event is asserted. Their intersection
has probability at least $2/9-1/18=1/6$.

Generate an exact uniform factored $c\le L$ using
[Kalai's factored-integer generator](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/2003-Generating_Random_Factored_Numbers_Easily-SODA.pdf),
with exact polynomial-time primality tests such as
[AKS](https://annals.math.princeton.edu/2004/160-2/p12).
Parity and squarefreeness are then directly testable. Test $\gcd(c,N)$;
a nonunit gives a proper factor because $c\le L<N$. For a unit, form
$D(c)$ and test the displayed quarter-population condition in every grid
bin. Reject failed multipliers and start with fresh randomness.

Every multiplier in the intersection above either returns a factor or
passes all tests with a fundamental discriminant. Consequently the mean
number of trials until one of those outcomes is at most six. A trial's
work may depend on its output; renewal with independent new trials does
not require cost/success independence.

The sieve is paid once. A multiplier trial costs at most
$Y_{\max}\mathrm{poly}(n)$ expected bit work, including generation,
all character tests and population counts. Once a multiplier passes,
choose one orientation $\mathfrak p_\ell$ over each selected split prime
by computing a square root of $D$ modulo $\ell$ and its quadratic-order
parity lift. These are known-prime computations with polynomial expected
bit cost per prime. The orientation is fixed for all later relations.
No square root modulo the unknown semiprime is supplied by this step.

## 5. Actual oriented products and distinct small-norm classes

Fix a passing multiplier. Let $G=\mathrm{Cl}(D)$ and
$g=|G/G^2|$. A word chooses one prime from each $\mathcal F_j(c)$,
and represents the product of its chosen oriented prime ideals. Write

$$
                         M=\prod_{j<J}|\mathcal F_j(c)|.
$$

Partition these $M$ words by their coset in $G/G^2$. Finite Cauchy gives
at least $M^2/g$ ordered pairs in the same coset. Their ideal products
lie in $G^2$, and their integer norms satisfy

$$
 a\le\prod_{j<J}(Y/R^j)^2
       =Y^{2J}R^{-J(J-1)}\le H-1<\sqrt\Delta/4.
$$

As in the [separated-prime product proof](separated-prime-product-density.md),
a fixed norm has at most $2^J$ ordered word-pair representations. Unique
factorization and disjoint bins determine the unordered pair of primes
in each bin; only their assignment to the two words can change.

Distinct norms in this family give distinct ideal classes. Here is a
direct proof. Suppose two oriented products $I,J'$ have the same class,
so $J'=(\alpha)I$. Put $a=\mathrm{Norm}(I)$ and
$\gamma=\alpha a$. Since $I\overline I=(a)$,

$$
 J'\overline I=(\gamma)
$$

is an integral ideal; hence $\gamma$ is an algebraic integer. Its norm is
$\mathrm{Norm}(I)\mathrm{Norm}(J')<\Delta/16$. Write
$\gamma=(u+v\sqrt D)/2$ with the appropriate integer parity condition.
If $v\ne0$, then

$$
 \mathrm{Norm}(\gamma)=(u^2+\Delta v^2)/4\ge\Delta/4,
$$

a contradiction. Thus $\gamma$ is a rational algebraic integer, hence an
integer. An integer principal ideal has equal valuations at the two
prime ideals above every unramified split prime. In $J'\overline I$ those
valuations are respectively the exponents in $J'$ and $I$, because one
fixed orientation was used throughout. They are equal at every prime,
so $I=J'$, and their norms coincide.

The products are primitive: none contains both prime ideals above a
base prime. Equivalently, their associated forms have centered coefficient
$|b|\le a$ and

$$
 c_{\rm form}=(b^2+\Delta)/(4a)>a.
$$

They are already reduced. The unramified support prevents $|b|=a$ when
$a>1$, so no boundary sign ambiguity identifies different products.
These are the usual ideal/form conventions used in the separate raw
class-source proof.

It follows that the number of distinct target classes in $G^2$ whose
reduced norms are supported on the selected base is at least

$$
                         \frac{M^2}{g\,2^J}.
$$

The words, hidden cosets and target classes are counting objects. The
algorithm does not enumerate them or compute a coset label for a word.

## 6. Cancellation against the raw square-class source

This is the precise external input from the
[raw ideal-class source](raw-ideal-class-source.md): one public raw
proposal costs $\mathrm{poly}(n)$ expected bit work and gives each class
at least $1/(\sqrt\Delta\,\mathrm{poly}(n))$ raw probability, or a
verified earlier factor under its proved coupling. The source also proves
the conditional distortion and ambiguous-class readout needed after a
relation is selected. Those acquisition and readout proofs are not
assumptions derived from the multiplier argument here.

For a finite abelian group, the squaring map has kernel size
$|G[2]|=|G/G^2|=g$, and every element in its image has exactly $g$
preimages. Summing the raw masses of the preimages of the target classes
therefore gives the actual raw smooth acceptance lower bound

$$
 \rho\ge
 \frac{M^2}{2^J\sqrt\Delta\,\mathrm{poly}(n)}.
$$

The genus loss cancels. In particular, no class-number estimate is needed
to normalize a rejected-to-success class sampler: the calculation uses
the raw form-or-failure source directly.

## 7. Uniform asymptotics and complete paid cost

Put $v=\log N$. The integer schedules satisfy

$$
 J=(1/2+o(1))\sqrt{v/\log v},\qquad
 \log L=(10+o(1))t_N,
 \qquad v\le\log\Delta\le v+\log L+\log4.
$$

Uniformly over every accepted multiplier,

$$
 \log H=\tfrac12\log\Delta+O(1),\qquad
 \log Y=\frac{\log(H-1)}{2J}
          +\frac{J-1}{2}\log R+O(1)
        =(1/2+o(1))t_N.
$$

The geometric-bin term is retained here; it is larger than $O(\log n)$
in general. What is $O(\log n)$ is the **variation** of $\log Y$ as $c$
varies, because $J$ is fixed and $\log H$ changes by $O(t_N)$.
Consequently $b_+-b_-=O(\log n)$,
$B_{\rm grid}=O(J+\log n)$, and
$\log x_{\min}=(1/2+o(1))t_N$.

The elementary Chebyshev-bin estimate proved in the
[separated-product note](separated-prime-product-density.md#3-an-elementary-populated-bin-bound)
gives, eventually and uniformly over all grid bins,

$$
 |\mathcal F_j(c)|\ge\frac{Y}{32R^j\log Y}.
$$

In particular all grid counts grow as $\exp((1/2+o(1))t_N)$, while
$Z_0=O(1)$ and
$Y_{\max}^2/L=\exp((-9+o(1))t_N)$. Every finite public guard in
Section 2 therefore holds eventually. Also $L<N$, $Y_{\max}<N$, and
$u\to\infty$. Thus fallback is confined to finitely many inputs.
All radicands and grid indices have polynomial bit length.

Rounding $Y$ down to a power of two loses at most $2J\log2$ in the
logarithm of the product cutoff. Hence

$$
 \begin{aligned}
 2\log M
 &\ge 2J\log Y-J(J-1)\log R-2J\log\log Y-O(J)\\
 &\ge\log H-2J\log\log Y-O(J)\\
 &=\tfrac12\log\Delta-(1/2+o(1))t_N.
 \end{aligned}
$$

Since $J=o(t_N)$, the raw acceptance bound is

$$
                      \rho\ge\exp(-(1/2+o(1))t_N).
$$

The actual base size $h$ has
$\log h=(1/2+o(1))t_N$: the first split bin gives the lower bound and
$h\le Y$ gives the upper bound. Precomputing the common grid, acquiring
the multiplier with constant mean retries, and constructing all oriented
base ideals cost $Y_{\max}\mathrm{poly}(n)=\exp((1/2+o(1))t_N)$.

With the separately proved raw class source and readout, the batch
smoothness procedure and sparse kernel charge

$$
 T_{\rm preparation}
 +\widetilde O\!\left(h\,\mathrm{poly}(n)/\rho
                         +h^2\mathrm{poly}(n)\right).
$$

Both displayed terms fit $\exp((1+o(1))t_N)$. Accepted reduced norms have
$O(n)$ bits, so the same smoothness and exponent-acquisition accounting
applies. The sparse kernel uses a fresh block and only the exponent
vectors; the class-source proof supplies the conditional splitting law
and fresh-restart justification.

For comparison, if the fixed schedule is retuned to
$\log Y=(\beta+o(1))t_N$, then
$J\sim(4\beta)^{-1}\sqrt{v/\log v}$ and the corresponding density loss
is $(4\beta)^{-1}t_N$. With a sufficiently large fixed multiplier-range
constant, the same argument gives leading cost

$$
 \max\left\{\beta+\frac1{4\beta},\ 2\beta\right\}.
$$

Its minimum is $1$, at $\beta=1/2$, which is exactly the integer schedule
used above. This is a complete paid composition with the cited raw source,
not a claim that the bin-density argument itself acquires ideal classes
or solves the class-group relation problem.
