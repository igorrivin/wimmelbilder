# A public prescribed-norm family and its exact relation rank

One can construct a single irreducible field containing several fresh
seed-square atoms with prescribed prime polynomial values and a shared
norm denominator in polynomial work. Their quotients have norm one.
This avoids rejecting random field values for this particular
family. It also has an exact limitation: the resulting atoms are
multiplicatively independent. Their quotient rows supply only
seed-cancelling relations, so this construction does not improve the
complete factoring bound.

The construction changes the field and its points jointly. It is not
a new claim about the unchanged coefficient distribution in the
[multilevel source](https://crypto.sjtu.edu.cn/factoring.pdf).
Its private-root accounting is the one in
[the shared-root readout](shared-root-quotient-readout.md).
The ideal, signature, rank, probability and cost arguments below are
ordinary mathematics. No numerical experiment is involved.

## 1. Public construction from fresh squares

Let $N>3$ be odd. If $3\mid N$, return the verified proper factor
$3$; otherwise proceed. Fix an odd integer $d\ge3$ and acquire
independent uniform unit seeds $h_1,\ldots,h_d$ by the existing
finite-bit sampling and gcd procedure. Expose only

$$
                  \sigma_i=h_i^2\pmod N.
$$

All subsequent choices depend on these squares and public integers,
not on the private representatives. The deterministic construction
below is polynomial in $n=\mathrm{bitlength}(N)$ and the numerical
degree $d$. Seed acquisition has expected polynomial cost, with any
proper gcd serving as an early factor exit.

For each $i$, choose the canonical CRT representative
$t_i\in[0,3N)$ satisfying

$$
             t_i\equiv\sigma_i\pmod N,\qquad t_i\equiv0\pmod3,
$$

and set $a_i=t_i+3N(i-1)$. These are distinct increasing positive
multiples of $3$, separated by at least $3$, even if some exposed
squares coincide. They satisfy $a_i<3Nd$.

Put $s=\prod_i\sigma_i\pmod N$. Acquire $s^{-1}$ by the extended
Euclidean algorithm. Choose the canonical CRT representative
$A_0\in[0,3N)$ satisfying

$$
                    A_0\equiv3s^{-1}\pmod N,
                    \qquad A_0\equiv1\pmod3,
$$

and put $A=A_0+3N$. Thus

$$
            3<A<6N,\qquad \gcd(A,3N)=1,
            \qquad A\prod_i\sigma_i\equiv3\pmod N.
$$

Construct the actual polynomial

$$
                    f(T)=A\prod_{i=1}^d(T-a_i)+3.
$$

Its leading coefficient is $A$. Every nonleading coefficient is
divisible by $3$, and its constant coefficient is divisible by $3$
but not by $9$: the product of the $a_i$ is divisible by $3^d$.
The polynomial is primitive, since a common coefficient divisor must
divide both $A$ and $3$. Eisenstein's criterion at $3$ proves that
$f$ is irreducible over $\mathbb Q$. No irreducibility search or
factorization of a large coefficient is needed.

Since $d$ is odd,

$$
                  f(0)=-A\prod_i a_i+3\equiv0\pmod N,
                  \qquad f(a_i)=3\quad(1\le i\le d).
$$

Let $K=\mathbb Q(\alpha)$ with $f(\alpha)=0$, and define
$\zeta_i=a_i-\alpha$. Their actual rational norms and product are

$$
            \mathrm N_{K/\mathbb Q}(\zeta_i)=3/A,
                     \qquad \prod_i\zeta_i=3/A.
$$

Thus the normalized polynomial values are prescribed primes; the
nonintegral atom norm has only the explicitly known denominator $A$.
No assertion that $A$ has been factored is made or needed.

For the modular map put $\beta=A\alpha$. The polynomial
$g(T)=A^{d-1}f(T/A)$ is monic and integral, and $g(0)\equiv0\pmod N$.
Consequently $\beta\mapsto0$ defines an actual map
$\mathbb Z[\beta]\to\mathbb Z/N\mathbb Z$. Localize at $A$ and
the atoms, whose images are units. Then

$$
                         \zeta_i\longmapsto a_i\equiv\sigma_i.
$$

The construction does not require inversion of the discriminant modulo
$N$. It uses this explicit localized atom ring, not evaluation of
arbitrary rational pivots introduced by a later relation algorithm.

The coefficient bound
$\|f\|_\infty\le6N(1+3Nd)^d+3$ gives bit length
$O(d(n+\log d))$. The monic model, original atoms and their public
modular evaluations have polynomial description size in $n,d$.
Polynomial multiplication, the CRT operations and these descriptions
are all charged. Numerical $A$ or $N$ is never enumerated.

## 2. The atoms have one common fractional ideal

All principal fractional ideals $(\zeta_i)$ in the maximal order of
$K$ are equal. This assertion is proved locally; computing the maximal
order or factoring $A$ is not an algorithmic prerequisite.

Let $v$ be the valuation at any prime ideal and write its underlying
rational prime as $p$.

* If $p\nmid3A$, then $\alpha$ is locally integral, by the monic
  polynomial $f/A$ over $\mathbb Z_{(p)}$. Hence all $v(\zeta_i)$
  are nonnegative. Their sum is $v(3/A)=0$, so each is zero.
* If $p\mid A$, their sum is $-v(A)<0$. Some $\zeta_i$ therefore
  has negative valuation, forcing $v(\alpha)<0$. Since every $a_i$
  is integral, $v(a_i-\alpha)=v(\alpha)$ for every $i$.
* At $p=3$, all $v(a_i)\ge v(3)$ and $v(A)=0$. If
  $v(\alpha)\ge v(3)$, the product of the $\zeta_i$ would have
  valuation at least $d\,v(3)>v(3)$, a contradiction. Thus
  $v(\alpha)<v(3)$, and again all $v(a_i-\alpha)$ are equal.
  Their common value is $v(3)/d$.

These cases cover every prime ideal, proving the common fractional
ideal law. In particular

$$
                   u_i=\zeta_i/\zeta_d\quad(1\le i<d)
$$

are global algebraic units with norm one. They do not merely become
units after declaring all individual norm primes terminal. The ideal
law derives from the actual polynomial and the prescribed points.
The supplied atom descriptions suffice for the existing exact relation
algorithm; no norm-factorization query has been hidden here.

## 3. The field is forced to be totally real

Put $P(T)=\prod_i(T-a_i)$. At either point $a_j\pm1$, the factor
with index $j$ has magnitude one and all other factors have magnitude
at least two. Therefore

$$
                 |P(a_j\pm1)|\ge2^{d-1}>3>3/A.
$$

The two values of $P$ have opposite signs, since no other $a_i$ lies
in this interval. Adding $3/A$ changes neither sign. Thus $f$ has a
real root $\alpha_j\in(a_j-1,a_j+1)$ for every $j$. These intervals
are disjoint, so they contain all $d$ roots. In particular $K$ is
totally real. None of its roots equals an $a_i$, since $f(a_i)=3$.

This signature conclusion is part of the construction, not a random
signature assumption. Although the $d-1$ ratios above are units, a
totally real degree-$d$ field has enough unit rank to accommodate all
of them.

## 4. Exact multiplicative independence

Form the real logarithm matrix

$$
                    M_{ji}=\log|a_i-\alpha_j|.
$$

For $i\ne j$ its entries are positive, because
$|a_i-\alpha_j|>2$. At each embedding the product identity gives

$$
                          \sum_iM_{ji}=\log(3/A)<0.
$$

It follows that every diagonal entry is negative and

$$
                       |M_{jj}|>\sum_{i\ne j}|M_{ji}|.
$$

This proves nonsingularity directly. If $Mc=0$ with $c\ne0$, choose
$j$ with $|c_j|=\max_i|c_i|>0$. The diagonal term in row $j$ has
magnitude strictly larger than the sum of the possible magnitudes of
all remaining terms, a contradiction.

An integer multiplicative relation $\prod_i\zeta_i^{e_i}=1$ would
give $Me=0$ after taking the logarithm of the absolute value at every
real embedding. Hence $e=0$: the $d$ atoms are multiplicatively
independent. In particular their $d-1$ norm-one quotients are
multiplicatively independent units, and their generated subgroup has
rank exactly $d-1$.

For any graph of quotient rows built from these same atoms,

$$
        \prod_e(\zeta_{s(e)}/\zeta_{t(e)})^{c_e}=1
            \quad\Longleftrightarrow\quad Bc=0
            \quad\text{over the integers}.
$$

Here $B$ is the actual signed vertex incidence matrix. Therefore all
such row relations cancel the seed exponents exactly, not just modulo
two. The private and public square roots in the readout are identical.
The family acquires prescribed-norm unit rows cheaply, but acquires
no seed-visible relation from them.

## 5. The tempting scalar relation also cancels its seed incidence

One may add the known scalar $c=3/A$ as another element of $K$.
Since $c=\prod_i\zeta_i$, the full relation lattice of
$\zeta_1,\ldots,\zeta_d,c$ is generated by

$$
                              (1,\ldots,1,-1).
$$

Indeed substitution of $c$ turns any relation into a relation among
the independent $\zeta_i$. Its modular square is
$c\equiv\prod_i\sigma_i$, and the already available private root
is $h_c=\prod_i h_i$. Thus the actual seed-incidence matrix is
$[\,I\mid\mathbf1\,]$, which kills this relation over the integers.
It cannot be assigned a new independent seed coordinate.

Obtaining an independent private square root of this already fixed
residue would be a different acquisition problem. Alternatively taking
a known exact integer square for the prescribed product exposes its
integer square root and changes the conditional seed law. Neither
operation is provided by coefficient interpolation.

Every field, point and scalar used here is a public function of the
exposed squares, so the original seed-fiber symmetry remains intact.
The failure is the exact algebraic rank, not loss of that symmetry.
This diagnoses this explicit family only. A different joint field/point
construction with fewer independent unit directions or genuinely new
relations would require its own proof and cost analysis.

## 6. A signature restriction for the whole equal-norm linear family

There is a stronger restriction that does not depend on the CRT choices
above. Suppose $f(T)=A\prod_{i=1}^d(T-a_i)+c$ is irreducible of
degree $d$, the $a_i$ are distinct integers, $Ac\ne0$, and all
$(a_i-\alpha)$ have one common principal fractional ideal $J$.
Put

$$
 g=\gcd_{i>1}(a_i-a_1)>0,\qquad
 b_i=(a_i-a_1)/g,\qquad t=(c/A)/g^d.
$$

Each difference belongs to $J$, so integer Bézout gives $g\in J$.
The inclusion $(g)\subseteq J$ implies
$\mathrm N(J)\le g^d$. But $\mathrm N(J)=|c/A|$, hence
$|t|\le1$. After shifting and scaling the root equation is

$$
                         \prod_i(X-b_i)+t=0,
$$

with distinct integer centers $b_i$.

If $d\ge5$, at every $b_i\pm1/2$ the five smallest possible
distances to distinct integer centers are at least
$1/2,1/2,3/2,3/2,5/2$. All additional factors are greater than one.
Thus the product has magnitude at least $45/32>1$. Its signs on the
two sides of each center differ, and adding $t$ changes neither sign.
There is one root in each disjoint half-unit interval. Therefore every
field in this common-ideal equal-norm family with $d\ge5$ is totally
real. Changing the positive prescribed value, including to
$3\cdot2^k$, cannot change this conclusion while retaining the same
integer-linear atoms and common fractional ideal. No sufficient
clustering hypothesis is being substituted for the actual ideal law.

For a cubic, order the normalized centers as $0<u<v$. At the six
half-unit endpoints the product magnitude is at least
$(v-1/2)/4$. If $v\ge5$, this is at least $9/8>1$, again forcing
three real roots. Consequently a cubic with a complex pair in this
family must have $0<u<v\le4$.

The [checked cubic endpoint core](cubic-integer-endpoints-formalization.md)
derives the actual six signed integer endpoint bounds and their
$1/8$ margins after every shift $|t|\le1$. The common-ideal
normalization, intermediate-value argument, field signature, pattern
probability and complete construction costs remain ordinary.

This exceptional cubic option is rare for the actual independent-seed
source. Assume the gcd preprocessing has made $\gcd(N,6)=1$, and
require $a_i-m\equiv\sigma_i\pmod N$ for the three seed squares,
allowing arbitrary public choices of $m$ and CRT representatives.
Every mixed-signature output then supplies one of at most $36$
labeled patterns: six choices $0<u<v\le4$ and six permutations of
the labels. Each imposes

$$
       v(\sigma_{\rm middle}-\sigma_{\rm left})
          =u(\sigma_{\rm right}-\sigma_{\rm left})\pmod N.
$$

The nonzero coefficients to be inverted are at most $4$, so the gcd
guard makes them units. Given two independent exposed squares, this
equation determines at most one value of the third. Writing
$G=(\mathbb Z/N\mathbb Z)^{\times2}$, the probability is therefore
at most $36/|G|$. This bound already permits adaptive selection of all
public polynomial coefficients and CRT representatives after the
three squares have been seen.

From a pool of $s$ independent seeds, choosing any triple of distinct
seed indices after exposure
has probability at most $36\binom{s}{3}/|G|$ of meeting this necessary
condition. Under the retained rough-input source,
$|G|=N^{1-o(1)}$, so polynomially many fresh seeds do not acquire this
mixed-signature option with positive constant probability. This is a
bound for the stated field/signature operation, not for every possible
factor exit while processing the seeds, and not for other atom families
or other proved seed sources.
