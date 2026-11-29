# Short unit relations and admission of independent square images

Constructing more independently seeded positive units than the unit rank
has a quantitative restriction even when the field is chosen after all
public seeds are exposed. Uniformly bounded logarithmic heights force a
short primitive integer relation. Independent uniform square images
satisfy any one such relation with probability exactly the reciprocal
of the square-group size.

This note proves that restriction with explicit constants. A
self-contained gap gives the fixed-rank result; Dimitrov's explicit
Schinzel--Zassenhaus theorem strengthens its dependence on growing rank.
For polynomial expanded heights and rank
$r=o(\sqrt{n/\log n})$, the admission probability is
$N^{-1+o(1)}$. This is a restriction on this particular independently
seeded global-unit construction, not a lower bound for factoring or for
other shared arithmetic sources. The proof and its probability and cost
consequences are ordinary mathematics. The actual monomial fibers and
finite union count are separately
[Lean-checked](primitive-monomial-fibers-formalization.md).

## 1. The admission event

Let $r\ge1$, $d=2r+1$, and $s=r+1$. Let $G$ be a finite abelian
group and let $R_1,\ldots,R_s$ be independent uniform elements of $G$.
Fix a public integer height cap $H\ge1$.

An admitted tuple means that there exist:

- a degree-$d$ number field $K$ of signature $(1,r)$;
- global units $U_1,\ldots,U_s\in K$ of norm $+1$;
- a group homomorphism from their generated subgroup to $G$ that sends
  $U_i$ to $R_i$;
- the uniform logarithmic bounds specified below.

The field, its presentation, the units, and the homomorphism may all
depend on the entire public tuple and on additional public randomness.
There is no independence assumption on these choices. An actual modular
evaluation of the units supplies the required homomorphism whenever its
denominators are units and its algebraic identities are preserved.
Rational elements of norm one that are not global units do not satisfy
this definition.

Choose one embedding from each complex-conjugate pair and put

$$
 \lambda(U)=
   \bigl(2\log|\sigma_1(U)|,\ldots,
         2\log|\sigma_r(U)|\bigr)\in\mathbb R^r.
$$

The height condition is $\|\lambda(U_i)\|_\infty\le H$ for every
$i$. Norm $+1$ implies positivity at the unique real place and

$$
 \log U_{\mathrm{real}}=-\sum_{j=1}^r\lambda_j(U).
$$

The positive-norm unit group $E^+(K)$ is torsion-free: a root of unity
has real image $1$ or $-1$, and positivity leaves only $1$. In
particular, an exact relation can be divided by the gcd of its integer
exponents without introducing a nontrivial torsion value.

## 2. Two uniform separation bounds

First there is a self-contained bound independent of the field
discriminant. Set

$$
 \delta=\frac1{4\cdot3^{2r}},\qquad
 \eta_{\mathrm{el}}=\frac{\delta}{2r}
                   =\frac1{8r3^{2r}}.
$$

If $U\ne1$ is in $E^+(K)$ and
$\|\lambda(U)\|_\infty<\eta_{\mathrm{el}}$, every embedding has
absolute logarithm at most $\delta$. The real embedding is positive.
The nonzero algebraic integer $U-1$ consequently satisfies

$$
 \begin{aligned}
 1&\le|\mathrm N_{K/\mathbb Q}(U-1)|\\
  &\le(e^\delta-1)(e^\delta+1)^{2r}\\
  &\le2\delta\,3^{2r}=\frac12,
 \end{aligned}
$$

a contradiction. Here $e^\delta-1\le2\delta$ and
$e^\delta+1\le3$ follow from $0<\delta\le1/36$.
Thus distinct positive units have log vectors separated by at least
$\eta_{\mathrm{el}}$ in the sup norm, by applying the argument to their
quotient.

There is a sharper separation bound using an external theorem.
[Dimitrov, Theorem 1, p. 1](https://arxiv.org/pdf/1912.12545)
proves that a noncyclotomic monic irreducible integer polynomial of
degree $e>1$ has a root of absolute value at least $2^{1/(4e)}$.
The [Annals publication page](https://annals.math.princeton.edu/articles/22975)
records the same explicit result. For a nonidentity positive unit,
its minimal degree satisfies $1<e\le d$: a positive rational unit is
$1$, and the torsion case was excluded above. All its conjugates occur
among the embeddings of $K$, so

$$
 r\|\lambda(U)\|_\infty
 \ge\log\max_\tau|\tau(U)|
 \ge\frac{\log2}{4e}
 \ge\frac{\log2}{4d}.
$$

Since $\log2>1/2$, the rational number

$$
                         \eta=\frac1{8dr}
$$

is a valid separation bound. The remainder of the proof works with
either separation bound. No algorithm here evaluates logarithms or
computes a regulator.

## 3. An explicit short primitive relation

For any valid separation bound $\eta$, define the integers

$$
 C=2+\left\lceil\frac{4sH}{\eta}\right\rceil,
 \qquad M=C^r.
$$

Consider all $(M+1)^s$ products

$$
               \prod_{i=1}^sU_i^{a_i},
               \qquad 0\le a_i\le M.
$$

Their log vectors lie in $[-sMH,sMH]^r$. Partition this box using
half-open cubes of side $\eta/2$, with boundary cells included. The
number of cells is at most

$$
 \left(2+\left\lceil\frac{4sMH}{\eta}\right\rceil\right)^r
 \le(MC)^r=M^{r+1}=M^s<(M+1)^s.
$$

For the inequality, use
$2+\lceil Mx\rceil\le M(2+\lceil x\rceil)$ for integer $M\ge1$.
No cell contains two distinct positive units, because their log
difference would have sup norm smaller than $\eta$. Therefore two
different exponent vectors give the same unit. Subtracting them gives
a nonzero integer relation with all coefficients bounded by $M$.
Dividing the coefficients by their positive gcd still gives a relation,
because $E^+(K)$ is torsion-free.

Consequently every admitted tuple supplies a vector

$$
 e\in\mathbb Z^s\setminus\{0\},\qquad
 \gcd(e_1,\ldots,e_s)=1,\qquad
 |e_i|\le M,\qquad
                  \prod_{i=1}^sU_i^{e_i}=1.
$$

This argument does not assume that the supplied units generate the
full unit group or that their independence has been certified.

## 4. Exact probability and adaptive field choices

For a fixed primitive vector $e$, the homomorphism

$$
 \Phi_e:G^s\longrightarrow G,
 \qquad \Phi_e(g_1,\ldots,g_s)=\prod_i g_i^{e_i}
$$

is surjective. Indeed integers $b_i$ with $\sum_i b_i e_i=1$ send
any $g\in G$ back to the tuple $(g^{b_1},\ldots,g^{b_s})$.
Every fiber thus has $|G|^{s-1}$ elements, and

$$
             \Pr\left[\prod_iR_i^{e_i}=1\right]=\frac1{|G|}.
$$

Every admitted field and unit system produces one of the primitive
vectors in the same public box. A union bound therefore gives

$$
 \boxed{\quad
 \Pr[\text{admission}]
 \le\min\left\{1,\frac{(2M+1)^s-1}{|G|}\right\}.
 \quad}
$$

No union over fields, discriminants, integral models, or homomorphisms
is needed. Choosing any of them adaptively cannot remove the necessary
bounded group relation.

For the actual semiprime source, let $N=pq$ with distinct primes
$p,q\ge5$, and let $G=\mathrm{QR}_N$. Then

$$
                |G|=\frac{(p-1)(q-1)}4\ge\frac{6N}{35}.
$$

This uses no balance or roughness assumption on the two primes.
Uniform unit seeds squared modulo $N$ are uniform in $G$.
The probability statement concerns this unit-source law. Proper gcd
exits encountered when drawing or processing seeds are separate
successful outcomes, not events ruled out by the admission bound.

The mixed-family normalization is also covered. If
$\sigma_0,\sigma_1,\ldots,\sigma_s$ are independent uniform elements
of $G$ and

$$
                         R_i=\sigma_i\sigma_0^{-2},
$$

then conditional on $\sigma_0$ the $R_i$ remain independent uniform
elements of $G$. Apply the same bound conditionally and average. This
argument does not apply to a common normalizing factor chosen from all
the remaining seeds without a separate source-law proof.

An algorithm may inspect a larger raw seed pool before choosing the
units. If at most $T$ independent seeds were drawn, a union over ordered
choices of $s$ distinct indices multiplies the bound by at most $T^s$.
If an additional distinct seed supplies the normalizing base, use
$T^{s+1}$. Public adaptive stopping at a deterministic cap $T$ is
covered by exposing the entire capped iid pool. A cap on only the
number of successful, conditionally retained seeds is insufficient.

## 5. Rank and height consequences

With the elementary separation bound,

$$
 \log\bigl((2M+1)^s\bigr)
       =O\bigl(r^2\log((r+1)(H+2))+r^3\bigr).
$$

For fixed rank and $H$ polynomial in $n=\mathrm{bitlength}(N)$,
the box has polynomial size and the admission bound is
$\mathrm{poly}(n)/N$.

Using Dimitrov's separation bound gives the explicit choice

$$
 C=2+32dr(r+1)H,\qquad M=C^r,
$$

and hence

$$
 \log\bigl((2M+1)^s\bigr)
       =O\bigl(r^2\log((r+1)(H+2))\bigr).
$$

In particular, with a uniform cap $H\le n^c$ for a fixed constant $c$,

$$
 r=o\!\left(\sqrt{\frac n{\log n}}\right)
 \quad\Longrightarrow\quad
       \Pr[\text{admission}]
       \le N^{-1+o(1)}=2^{-n+o(n)}.
$$

A polynomial-sized raw seed pool changes the logarithm of the bound
by only $O((r+1)\log n)$, so the same conclusion holds. More generally,
if this construction has admission probability at least $n^{-c'}$
and $H\le n^c$, then its rank must be
$\Omega(\sqrt{n/\log n})$. For ranks already exceeding $n$ that last
conclusion is automatic; for $r\le n$ it follows directly from the
displayed bound. This is a necessary condition, not a constructor at
that rank.

These are logarithmic-height bounds, not bounds on a short symbolic
description alone. For completeness, if an integral defining element
$\beta$ has monic degree-$d$ polynomial with coefficient bit bound
$n_0$, and

$$
 U=\frac{P(\beta)}D,\qquad \deg P<d,
$$

has integer numerator coefficients and nonzero integer denominator of
bit bound $L_0$, the elementary root bound gives
$|\tau\beta|\le1+2^{n_0}$. Every embedding of $U$ has upper log bound
$L_0+\log d+(d-1)(n_0+1)$ after harmless enlargement. Norm one bounds
the negative logarithms by $(d-1)$ times the same quantity. Thus, for
example,

$$
                H=2d\bigl(L_0+d(n_0+1)+d+2\bigr)
$$

is an integer-computable safe cap. Polynomial expanded coefficient
heights and polynomial degree give polynomial $H$.
A power product with a short binary exponent may instead have
exponentially large expanded height; this theorem does not replace
that height by the bit length of the exponent.

## 6. Direct acquisition of the same short-relation event

For fixed $r$ and polynomial $H$, the entire integer box
$[-M,M]^s$ is polynomial-sized. Test its primitive nonzero vectors
directly by modular exponentiation and inversion:

$$
                         \prod_iR_i^{e_i}\stackrel?=1.
$$

No field or unit-group computation is needed for this test. Every
admitted field from the theorem guarantees that some test succeeds,
although a successful modular test need not come from any such field.
The test costs polynomial bit work: the number of vectors is
polynomial, and their integer coefficients have $O(\log M)$ bits.

Suppose $R_i=z_i^2\pmod N$ and, conditional on all public images,
the retained $z_i$ are independent uniform four-root fibers. Choose a
successful $e$ using only those images and independent public coins.
It is primitive, so at least one
$e_i$ is odd. Then

$$
                   Z=\prod_i z_i^{e_i},\qquad Z^2=1\pmod N
$$

is uniform among the four square roots of one: conditional on every
other private root, multiplication by that odd-powered root transports
the four-element kernel bijectively. Therefore
$\gcd(Z-1,N)$ is a proper factor with probability exactly $1/2$.
For normalized images $R_i=\sigma_i\sigma_0^{-2}$, the retained roots
can be taken as $z_i=h_i/\sigma_0$, where $h_i^2=\sigma_i$.

This is a paid way to discover the same bounded-relation event. It
does not give that event a larger probability for the independent
uniform source. It also identifies a scope requirement for any changed
source: a useful frequency of these relations and a surviving private
root-fiber law would already support direct readout. Manufactured
product or quotient rows must instead be checked against their actual
seed-incidence matrix, as in the
[shared-root readout](shared-root-quotient-readout.md); a formal odd
coefficient on a manufactured row is not itself a fresh private root.

## 7. Consequence for the next constructor

The bounded-height unit enumeration in
[the saturation note](cubic-unit-saturation.md#8-enumerating-all-bounded-height-quadratic-atoms)
solves a fixed-field search after a full-rank short-unit family is
supplied. The present theorem also permits the field to vary, and shows
why that search alone cannot acquire an excess independently uniform
unit image at useful probability in fixed or sufficiently small rank.

A remaining route is to let the degree and rank grow enough to escape
the displayed admission bound while keeping the actual field, atoms,
and expanded heights polynomially bounded. Once those objects are
acquired, the
[shared-atom relation method](s-unit-relation-readout.md)
uses an exact multiplicative-relation algorithm polynomial in the
supplied algebra and atom data; full unit-group saturation in growing
degree is not required for that readout. The next
[interpolation equations](growing-degree-unit-interpolation.md) force
global units and admit polynomial completion for supplied pairwise
coprime quadratic parameters. The later
[two-star construction](two-star-global-selection.md) acquires their
full selection in one shared canonical endpoint window, with distinct
images. Its independent-base sampler has sparse admission; a useful
joint source remains to be constructed. Changing the source law or
allowing large expanded
heights are different possibilities whose full acquisition and
private-root costs must likewise be proved.
