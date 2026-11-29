# Degree required by a simultaneous-square pencil

For fixed distinct quadratic seed coefficients, the curve carrying all
$k$ designated pair roots has geometric gonality exactly $2^k$.
Consequently a nonconstant rational one-parameter family of effective
degree-$d$ divisors on this curve requires $d\ge2^k$. This excludes one
specific way of constructing the small-degree fields sought by an
integral-order sign-fiber reader.

It does not bound the degree of an individual point. Indeed, the curve
has rational points above $Y=0$. It also does not cover constructions
that vary the seed coefficients, or prove a source-frequency bound.
These are ordinary geometric arguments; no numerical experiment or
Lean attribution is used.

## 1. The actual simultaneous cover

Fix distinct nonzero rational numbers $C_1,\ldots,C_{2k}$ and put

$$
 q_i(Y)=Y^2+C_iY-1,\qquad
 Q_j(Y)=q_{2j-1}(Y)q_{2j}(Y),\qquad 1\le j\le k.
$$

The source's designated pairs $(q_{2j},q_{2j+1})$ are obtained by
relabeling; its unpaired first quadratic is not part of this cover.
Every $q_i$ has distinct roots, since $C_i^2+4>0$. Two different
quadratics have no common root: subtraction gives
$(C_i-C_l)Y=0$, and neither has a zero root. Thus the $Q_j$ have
$4k$ distinct roots in total.

Let $X_j$ be the smooth projective curve over $\mathbb Q$ whose
function field is

$$
 \mathbb Q(Y)\bigl(\sqrt{Q_1},\ldots,\sqrt{Q_j}\bigr),
 \qquad X_0=\mathbb P^1.
$$

The simple-zero valuations show that these squareclasses remain
independent over $\overline{\mathbb Q}(Y)$. Hence $X_j$ is
geometrically integral, its map to the $Y$-line has degree $2^j$,
and $X_j\to X_{j-1}$ has degree two.

At each root of one $Q_i$, exactly one squareclass has odd valuation.
The inertia group has order two, with $2^{j-1}$ geometric points
above that branch value. There is no other finite ramification.
Infinity is unramified: each $Q_i$ is monic of degree four, and
$Y^{-4}Q_i(Y)$ has a square root with constant term one in the
power-series parameter $Y^{-1}$ over the algebraic closure.
Riemann–Hurwitz therefore gives

$$
 2g_j-2=-2\cdot2^j+4j\cdot2^{j-1},
 \qquad g_j=1+2^j(j-1).
$$

For $j=0$ this also gives $g_0=0$. In particular $X_1$ has genus
one, as in the [single-pair analysis](ratio-square-specializations.md).

## 2. Exact geometric gonality

The $Y$-map proves $\mathrm{gon}(X_j)\le2^j$. Here and below
gonality is computed after extending the constants to an algebraic
closure. We prove the reverse bound by induction, starting with
$\mathrm{gon}(X_0)=1$.

Let $f:X_j\to\mathbb P^1$ be a nonconstant map of degree $d$.
If its rational function belongs to the subfield of $X_{j-1}$,
then it factors through the degree-two map and induction gives
$d\ge2\cdot2^{j-1}=2^j$.

Otherwise that function and the subfield of $X_{j-1}$ generate
the entire function field of $X_j$, because the extension has
degree two. The joint map to $X_{j-1}\times\mathbb P^1$ is
therefore birational onto its image. The Castelnuovo–Severi
inequality gives

$$
                         g_j\le2g_{j-1}+d-1.
$$

Substituting the actual genera gives

$$
                     d\ge g_j-2g_{j-1}+1=2^j.
$$

This proves $\mathrm{gon}(X_j)=2^j$. The exact version of
the genus inequality used here appears in
[Zywina, *Classification of modular curves with low gonality*,
Theorem 2.2, printed p. 5](https://pi.math.cornell.edu/~zywina/papers/lowgonality.pdf).
The proof above verifies its joint-map hypothesis; no conclusion
about the arithmetic distribution of the source is taken from it.

## 3. The scope of the pencil obstruction

Suppose a rational parameter supplies a nonconstant algebraic family
of effective divisors of degree $d$ on this fixed curve. Equivalently,
there is a nonconstant rational map from $\mathbb P^1$ to
$\mathrm{Sym}^d(X_k)$. Properness extends this map across its
finitely many initially missing parameter values.

Its composite with the degree-$d$ Picard variety is constant:
an abelian variety has no nonconstant rational curves in
characteristic zero. One may identify this Picard variety with
the Jacobian using a point above $Y=0$. Therefore the divisor
family lies in one complete linear system. Since the family is
nonconstant, that system has at least two independent sections.
Choose a pencil and remove its fixed part. It gives a nonconstant
map $X_k\to\mathbb P^1$ of degree at most $d$. The theorem thus
forces

$$
                                  d\ge2^k.
$$

In particular, this construction cannot give a rational pencil of
degree-$d$ points in the range $2^k\ge2d$. That range is sufficient
for a sign-fiber comparison with at most $d$ allowed patterns to
have a constant success probability. The statement here concerns
the source construction, not the validity or cost of that reader.
The reader can use its actual initial fiber dimension, which may
be smaller than $d$; the geometric theorem does not exclude that
separate advantage.

If $F$ is an irreducible polynomial of degree $d$ with root
$\alpha$, and all $Q_j(\alpha)$ are squares in
$K=\mathbb Q(\alpha)$, those roots give a degree-$d$ point on
$X_k$ whenever $\alpha$ is outside the branch locus. Its residue
field is exactly $K$, since it contains the coordinate $\alpha$.
The present source avoids the branch locus because it has value
two at every quadratic root. Normalizing the pair products by
fourth powers of a reference atom does not change this point
condition.

This observation does not exclude such an individual point.
For example, $Q_j(0)=1$ for every $j$, so all choices
$(Y,w_1,\ldots,w_k)=(0,\pm1,\ldots,\pm1)$ give rational points.
They do not supply the source's irreducible defining polynomial,
modular root condition or prescribed independent square images.
Likewise, singular reduction at the modular root does not change
the characteristic-zero cover just analyzed.

A construction varying the $C_i$ changes the curve and is outside
the fixed-curve pencil theorem. Finding isolated low-degree points
with the required source quotient and congruences is also outside
it. Neither operation is acquired here. In particular, the
exponential genus and gonality are not a lower bound for all
source algorithms, and no factoring-runtime lower bound follows.
