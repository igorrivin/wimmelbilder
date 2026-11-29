# Broad-band private shapes from an actual prime population

A bandwise population of good primes supports a larger initial
coordinate family with a better proved density. The count below
uses exactly $2k$ distinct primes per coordinate, all between
$Y^{1/4}$ and $Y^{3/4}$. It gives a shape probability at least

$$
 \frac{(\delta/16)^{4k}}
      {512k^2e^2((2k)!)^2},\qquad Y=2^e,
$$

under the explicit population hypotheses below. Its logarithmic
loss is $4k\log k+O_\delta(k+\log(ke))$.

This is a finite count of actual integer products. It uses no
Dickman estimate for an arbitrary subset of primes, does not
enumerate the products, and does not sample their square roots.
The proposal remains the existing uniform private unit. A
common public pool supplying the stated good primes, and the
cost and success of their top searches, are separate premises.
No complete improved factoring bound is asserted here.

The narrow-family comparison is
[the prescribed-shape count](private-shape-density-sharpness.md).
The earlier [separated-bin product count](separated-prime-product-density.md)
keeps one prime per fixed bin and bounds product representations.
Here the bin assignments themselves vary subject to a central
sum; that additional count cancels the repeated logarithmic
prime-density loss.

## 1. Finite hypotheses and the coordinate height

Let $N\ge3$ be odd, $h_N=2^{\omega(N)}$,
$n=\mathrm{bitlength}(N)$, and $k\ge1$. Retain the exact initial
scale

$$
 e=\left\lfloor\frac{n-5}{2k}\right\rfloor-1,\qquad Y=2^e,
 \qquad e\ge12.
$$

Put

$$
 A=\lceil e/4\rceil,\qquad B=e-1-A,\qquad
 W=B-A,\qquad m=2k.
$$

For every integer $a\in[A,B]$, suppose a fixed public pool
has a set $\mathcal G_a$ of good unit primes in
$(2^a,2^{a+1}]$. These sets are disjoint. Assume, for a
fixed $0<\delta\le1$,

$$
 G_a=|\mathcal G_a|\ge\frac{\delta\,2^a}{e},
 \qquad G_{\min}=\min_aG_a\ge2h_Nm^2.
$$

For distinct-odd-prime semiprimes $h_N=4$, giving the bound
$8m^2$. The more general statement is needed when the same
algorithm is called recursively on other odd integers.

The sets need not be known or enumerated by the algorithm.
They must exist for the same pool chosen before the private
root; a separate pool theorem must justify this premise.

The endpoints give

$$
 A+B=e-1,\qquad W+1=e-2\lceil e/4\rceil\ge e/4,
 \qquad kW+1\le2ke.
$$

Every prime in the sets lies in $(Y^{1/4},Y^{3/4}]$.
The hypothesis follows, for example, from an actual uniform
positive-density good-prime bound in each of these dyadic
bands, once its numerical constant and finite guards are
checked. Density in only the original top band is not enough.

The old exact height inequality is retained:

$$
                         16(2Y)^{2k}\le N.
$$

For its companion lower bound, write
$n-5=2k(e+1)+r$ with $0\le r\le2k-1$. Then

$$
             \frac{(2Y)^{2k}}N
                 >2^{-5-r}\ge\frac1{16\cdot4^k}.
$$

This integral remainder, rather than a rounded asymptotic
height, is used in the final constant.

## 2. The central band-assignment count

Let $c_s$ count ordered $k$-tuples of integers from $[A,B]$
whose sum is $s$. They have at most $kW+1$ possible sums and

$$
                         \sum_sc_s=(W+1)^k.
$$

Reflecting every entry by $a\mapsto A+B-a$ bijects tuples
of sum $s$ with those of sum $k(A+B)-s$.
Consequently the number $V$ of ordered $2k$-tuples with
total sum $k(e-1)$ is

$$
 V=\sum_sc_s^2
       \ge\frac{(W+1)^{2k}}{kW+1}
       \ge\frac{(e/4)^m}{2ke}.
$$

The first inequality is just Cauchy--Schwarz. No local
limit theorem or unproved distribution of band assignments
is used.

For every such band tuple $(a_1,\ldots,a_m)$, choose
$\ell_i\in\mathcal G_{a_i}$. Its integer product satisfies

$$
          (Y/2)^k<\prod_i\ell_i
                    \le2^{\sum_ia_i+m}=(2Y)^k.
$$

Thus the entire family has the same upper coordinate
height required by the original shortest-vector argument.

## 3. Distinct primes and the product population

For a fixed band tuple, independent uniform choices of
its primes have a repeated prime with probability at most

$$
             \frac{\binom m2}{G_{\min}}
                    \le\frac1{4h_N}\le\frac18.
$$

Terms from different bands cannot collide. Retaining only
distinct choices therefore keeps at least half of the
$\prod_iG_{a_i}$ words. Moreover

$$
 \prod_iG_{a_i}
     \ge(\delta/e)^m\,2^{k(e-1)}.
$$

Let $\mathcal S$ be the positive integers represented by
these distinct-prime words and let $S=|\mathcal S|$.
Every member is squarefree with exactly $m$ factors.
Unique factorization gives exactly $m!$ ordered words
for each member, since all permutations still satisfy
the same band-sum condition. Hence

$$
 \begin{aligned}
 S
 &\ge\frac{V}{2m!}(\delta/e)^m2^{k(e-1)}\\
 &\ge\frac{(2Y)^k}{4ke\,m!}
                           \left(\frac{\delta}{8}\right)^m.
 \end{aligned}
$$

The family is defined by prime membership and band counts,
not by exact products within a bin. This symmetry also
controls common prime factors between two members.
For any fixed count profile in the bins, the allowed
subsets within a bin are uniform under permutations
of that bin's primes. Thus for $\ell\in\mathcal G_a$,

$$
      \frac{|\{s\in\mathcal S:\ell\mid s\}|}{S}
                \le\frac{m}{G_a}\le\frac{m}{G_{\min}}.
$$

This holds after averaging over all profiles. Writing
$s_\ell=|\{s\in\mathcal S:\ell\mid s\}|$, we have
$\sum_\ell s_\ell=mS$, and therefore

$$
       \sum_\ell s_\ell^2
                 \le\frac{m^2}{G_{\min}}S^2
                 \le\frac1{2h_N}S^2.
$$

The left side bounds every ordered pair sharing a prime,
without requiring independence of the products.

## 4. Same square class, coprimality and the actual root proposal

The unit group modulo odd $N$ has $h_N$ square classes
and exactly $h_N$ roots of every unit square. This follows
from the two roots of one at each odd prime power and CRT.
At least $S^2/h_N$ ordered pairs from $\mathcal S^2$ have
the same square class. Removing all pairs sharing a
prime leaves at least $S^2/(2h_N)$ coprime pairs with square
quotient.

Their positive coordinates are at most $(2Y)^k$, so
their squared Euclidean norms are at most $N/8$.
A collision of two modular quotients has cross-difference
divisible by $N$ and of absolute value less than $N$.
Coprimality then identifies the fractions. Similarly,
an independent lattice vector no longer than a counted
pair would have a nonzero determinant divisible by $N$
and of absolute value at most $N/8$. Each pair is
therefore the unique shortest vector up to sign in its
modular lattice. This is the same geometric argument
as for the narrow family.

For the unchanged uniform private unit $H$, its square
$R=H^2$ is uniform on $\mathrm{QR}_N$.
The probability of one of the counted shapes is at least

$$
                          \frac{S^2}{2\varphi(N)}
                                   \ge\frac{S^2}{2N}.
$$

The factor $h_N$ from the root fiber cancels the one in the
same-class count. No assumption that a recursive operand is
semiprime has been made.

Using Sections 1 and 3 and $m=2k$ gives the more precise
finite bound

$$
 \Pr(\text{counted shape})
 >
 \frac{\delta^{4k}}
 {512\,2^{14k}k^2e^2((2k)!)^2}
 \ge
 \frac{(\delta/16)^{4k}}
 {512k^2e^2((2k)!)^2}.
$$

All gcd exits are additional successes. This is a lower
bound for the underlying shape event, before the
subsequent recursive and top-search success estimates.

For fixed $\delta>0$, the last expression has logarithmic
loss at most

$$
                    4k\log k+O_\delta(k+\log(ke)).
$$

In the retained regime $k=\kappa d$ with fixed $\kappa$
and $d\asymp(n/\log n)^{1/3}$, this is

$$
                    (4/3+o(1))k\log n.
$$

The narrow-family loss was $(2+o(1))k\log n$.
This improves the finite shape-density lower bound if
the same public pool supplies the required band populations.
It is not yet a repriced complete descent theorem.

## 5. What the program would have to change

The source still draws a private unit and releases only
its square. After the same planar lattice reduction and
coordinate factorization, one can accept squarefree
coordinates with at most $2k$ prime factors, all in
$(Y^{1/4},Y^{3/4}]$. The counted subset above is included;
the algorithm need not test its central band-sum constraint.

The new interval can be tested with integer fourth powers,
and factor counts use the verified lists already acquired
by recursive factorization. There is no sieve through $Y$,
no enumeration of the prime-product family, and no
algorithmic evaluation of hidden square classes in this
argument. The rational coordinate cap remains
$\lceil\sqrt{2N}\rceil$.

There are now at most $4k$ top requests per retained row.
The common-pool theorem must handle every indicated band
with the required history and child-success guarantees.
Every additional request and failed attempt must be
charged. A theorem only about lower-level prime ideals,
or only about the original rational top interval, does
not automatically supply this extension.

Optional square-part removal can further enlarge the
accepted family but is unnecessary for this count.
If acquired factorizations give
$u=\epsilon_u a^2U$ and $v=\epsilon_v b^2V$ with unit
$a,b$, then

$$
 H'=(b/a)H,\qquad
 (H')^2=(\epsilon_u/\epsilon_v)\,U/V\pmod N.
$$

Multiplication by the known unit $b/a$ bijects the full
private root fibers, conditional on the complete public
transcript. The transformed public image need not remain
uniform, so the density proof above is applied to the
original uniform proposal before this normalization.
No new private direction is created.

The bandwise good-prime premise, its acquisition and
top-search costs remain the required arithmetic input.
The finite count itself neither changes the private-root
law nor assumes a smooth-number estimate for an arbitrary
good-prime subset.

For the preprocessed inputs in the retained parameter regime,
the larger population condition for general odd $N$ is compatible
with the same bandwise density. Indeed
$\omega(N)\le\log N/\log B$ and
$\log Y=(1/(2\kappa)+o(1))\log N/d$, so
$\omega(N)=o(\log Y)$. Also $\log m+\log e=o(\log Y)$.
Consequently $2h_Nm^2=o(Y^{1/4}/e)$, and the population lower
bound implies the required inequality eventually. This uses
the existing preprocessing; it does not compute $\omega(N)$
or use it as a program input.

The [finite Lean companion](balanced-band-words-formalization.md)
derives the central assignment count by an actual reflection
equivalence and finite Cauchy--Schwarz. Prime populations,
product multiplicities, coprimality, the CRT interpretation,
and the source costs remain ordinary arguments here.
