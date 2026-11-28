# A fixed-dimensional generating function for one affine carry

One single-scale carry from
[the coefficient-completion construction](halfturn-root-certificate-completion.md)
has an exact generating-function algorithm with polynomial bit complexity.
The construction below uses a bounded three-dimensional lattice polytope
and an established signed unimodular generating-function theorem. A
separate characteristic-two specialization argument handles all field
points without assuming that the rational summands have nonzero
denominators there.

This is an ordinary proof route, not an implemented lattice compiler or
a numerical observation. Its fixed-dimensional scope does not extend
automatically to a growing sequence of carry predicates.

## 1. The supplied single-scale function

Let $K=2^h$, $h\ge2$, and let $c$ be a canonical odd scale,
$1\le c<K$. For a physical lower unit $z=2u+1$, define the supplied mask
$$
 a(z)=[A\le u<B]\,[L\le(\alpha u+\beta)\bmod p<U],
$$
where $0\le A\le B\le K/2$, $p>0$ and $0\le L\le U\le p$.
The slope and offset may be signed integers. The original raw feature
language has $p\mid K/2$ and a unit slope; this argument does not need
those two additional restrictions. Empty intervals are handled directly.

For $y\in G_K$, put $z=c^{-1}y\bmod K$ in its canonical physical
range $0<z<K$. The single-scale correction is
$$
 e(y)=a(z)\,[(cz\bmod2K)\ge K].
$$
We seek its ordinary integer generating polynomial
$$
 G(Z)=\sum_{w=0}^{K/2-1} e(2w+1)Z^w
$$
or its reduction evaluated at a supplied point in a binary field.
The modular inverse defining $z$ is the inverse of the fixed scale
$c$, not an inverse of an independently varying operand.

## 2. A bounded three-dimensional encoding with no multiplicities

Use integer variables $(u,t,v)$ and the rational polytope
$$
 \begin{aligned}
 A&\le u\le B-1,\\
 L&\le\alpha u+\beta-pt\le U-1,\\
 1&\le c(2u+1)-K(2v+1)\le K-1.
 \end{aligned}
$$
Denote it by $\mathcal P$. All three coordinates are bounded: the first
lies in a bounded interval, and the other two lie in bounded affine
bands over it. Its defining integers have polynomial encoding length
in the supplied data; for canonical $h$-bit parameters this is $O(h)$.

For an admitted $u$, the first modular predicate determines exactly one
integer $t$. The last band requires that the ordinary quotient of
$c(2u+1)$ by $K$ is odd, namely $2v+1$; it therefore determines exactly
one $v$. Its remainder is the canonical odd number
$$
                 y=c(2u+1)-K(2v+1),\qquad 0<y<K.
$$
The output odd index is the integral affine expression
$$
 w=cu+(c-1)/2-Kv-K/2\in[0,K/2).
$$
Conversely, every admitted source point of the mask and carry gives
this unique lattice point. Multiplication by odd $c$ is a permutation
of $G_K$, so different admitted $u$ give different $w$. Thus the map
from $\mathcal P\cap\mathbb Z^3$ to output exponents is injective.
No projection multiplicity or parity-of-extensions correction is hidden.

Let
$$
 \mathcal F(X_0,X_1,X_2)
       =\sum_{(u,t,v)\in\mathcal P\cap\mathbb Z^3}X_0^uX_1^tX_2^v.
$$
It is a finite Laurent polynomial, and the exact integer identity is
$$
 G(Z)=Z^{(c-1)/2-K/2}\,\mathcal F(Z^c,1,Z^{-K}).
$$
Despite the Laurent notation in this representation, $G$ is a
polynomial of degree less than $K/2$, with coefficients zero or one.

## 3. The precise lattice theorem used

[Barvinok and Pommersheim, *An Algorithmic Theory of Lattice Points in
Polyhedra*, Theorem 4.4](https://library.slmath.org/books/Book38/files/barvinok.pdf)
gives, in fixed dimension $d$, a polynomial-time construction of
$$
 \mathcal F(X)=\sum_{i\in I}\epsilon_i
       \frac{X^{p_i}}{\prod_{j=1}^{d}(1-X^{v_{ij}})},
 \qquad \epsilon_i\in\{-1,1\},
$$
where each $d$-tuple of denominator vectors is a basis of
$\mathbb Z^d$. The theorem states complexity $L^{O(d)}$ in the input
encoding length $L$. In our application $d=3$, so the number of terms,
all exponent encodings and the total output length are polynomial in
$L$. Every denominator vector is primitive.

[Barvinok and Woods, *Short Rational Generating Functions for Lattice
Point Problems*, Theorem 3.1](https://www2.oberlin.edu/faculty/kwoods/research/gf-jams.pdf)
restates this signed unimodular result. Their Theorem 2.6 can additionally
perform monomial specialization over characteristic zero with denominator
index at most three. It may introduce rational coefficients. For binary
field evaluation below, retain the original signed multivariate
representation instead; do not reduce rational coefficients with even
denominators modulo two.

The injective encoding makes the more general distinct-image projection
algorithm unnecessary. A short multivariate expression plus its explicit
monomial substitution already represents the desired univariate
polynomial without expanding its potentially enormous degree.

## 4. Exact binary-field specialization with simple poles

Let $\mathbb F=\mathbb F_{2^D}$ be supplied with exact field arithmetic,
and initially assume $D\ge3$. Choose three explicitly
$\mathbb F_2$-linearly independent elements $\eta_0,\eta_1,\eta_2$.
For example, three distinct polynomial-basis vectors suffice. For a
nonzero evaluation point $z\in\mathbb F$, set
$$
 \ell=(c,0,-K),\qquad
 X_i=z^{\ell_i}(1+\eta_i\varepsilon)
       \quad\text{in }\mathbb F((\varepsilon)).
$$
Negative exponents of the $X_i$ are well-defined because their constant
terms are nonzero. Reduction of the signed integer rational identity
modulo two is legitimate: clearing its binomial denominators gives an
integer polynomial identity. Every specialized denominator is nonzero,
as proved next.

For a primitive denominator vector $v=(v_0,v_1,v_2)$, write
$b=z^{\langle\ell,v\rangle}$. Its denominator is
$$
 1-b\prod_{i=0}^2(1+\eta_i\varepsilon)^{v_i}.
$$
If $b\ne1$, it has order zero. If $b=1$, its linear coefficient is
$$
                \sum_{i=0}^2(v_i\bmod2)\eta_i\ne0.
$$
Primitivity implies that not all three coordinates are even, and the
chosen independence proves nonvanishing. Thus **every singular factor
has order exactly one**. This remains true when its output exponent
$\langle\ell,v\rangle$ is zero, or when $z$ is a root of unity.
It also covers negative integer coordinates. A monomial perturbation
alone would not give this simple-zero guarantee in characteristic two.

`PrimitiveRayFirstOrder` now checks this nonvanishing mechanism using
actual units, signed powers and finite products in the first-order pair
algebra. Primitivity is supplied by an integer Bézout certificate, from
which the nonzero parity vector is derived. Binary independence then
forces the linear coefficient to be nonzero. The connection from this
pair algebra to full series is ordinary; see its
[formal scope](primitive-ray-first-order-formalization.md).

Each rational summand has at most three denominator factors, hence pole
order $r_i\le3$. Divide each singular factor by $\varepsilon$ and
invert the resulting unit series. To extract the summand's Laurent
constant, compute the coefficient of $\varepsilon^{r_i}$ after this
normalization. Numerator jets through degree three suffice; an original
singular denominator factor needs its jet through degree four, because
division by $\varepsilon$ shifts its coefficients down by one. There
is no exponentially large Frobenius pole order.

There is a stronger finite-precision shortcut. In the ring truncated
modulo $\varepsilon^5$,
$$
                  (1+\eta\varepsilon)^8=1.
$$
Thus every signed perturbation exponent reduces modulo eight. The
construction of the actual unit and this signed exponent reduction
are checked in `DegreeFourJetExponent`; its
[scope note](degree-four-jet-exponent-formalization.md) separates the
nilpotent-ring identity from an implementation of truncated series.
The scalar exponent at $z\ne0$ independently reduces modulo $2^D-1$.
Input reading, dot products and integer reductions still cost work,
but no series powering depends on the numerical size of an exponent.
Unit-series inversions remain necessary for denominator factors.
Sum the Laurent
constants and multiply by $z^{(c-1)/2-K/2}$. The complete expression
$\mathcal F$ is a finite Laurent polynomial evaluated at units, so its
negative powers of $\varepsilon$ cancel and its constant is precisely
$G(z)$ reduced modulo two. Retaining the negative Laurent coefficients
also permits checking this cancellation, although that finite check
does not replace the global correctness of the lattice decomposition.

At $z=0$, compute $G(0)=e(1)$ directly by one fixed-scale inverse and
mask/carry membership. For the finitely many field degrees $D<3$, one
may instead count output exponents in each residue class modulo the
nonzero point's multiplicative order, which is at most three. Adding
the corresponding linear congruence quotient gives fixed dimension
four; integer lattice counts followed by parity determine the field
value. No large-field singularity argument is needed for these cases.

## 5. Encoding size and evaluation cost

Let the acquired signed decomposition have $T$ terms and let $B_*$ bound
the bit lengths of its exponents and substitution data. For fixed
dimension three, both $T$ and $B_*$ are polynomial in $L$. The
bounded-length jet evaluation uses $O(T(B_*+1))$ field additions and
multiplications and $O(T)$ field inversions, in addition to the
polynomial lattice construction. With conservative schoolbook field
arithmetic and powering inverses, a sufficient bit bound for this part
is
$$
             O\bigl(T(B_*+1)D^2+TD^3\bigr),
$$
plus input, field, certificate and output handling. This is polynomial
in the supplied encoding length and field degree. The fingerprint
itself occupies $D$ bits. Its polynomial can have $\Theta(K)$ possible
coefficient positions; those positions are not materialized.

A concrete implementation must acquire the signed unimodular
decomposition and retain enough evidence to validate it, charge its
whole binary encoding, and validate primitive rays and series divisions.
The theorem is not a claim that an existing Euclidean mask evaluator
already implements this compiler. An acquired short characteristic-zero
specialization and this characteristic-two jet algorithm also have
different coefficient representations; they must not be conflated.

Linearity permits separate treatment of an explicitly supplied XOR of
raw masks and retention of all output vectors. The number and encoded
size of those summands remain part of the input and work bounds.

## 6. The fixed-dimensional boundary

One added carry of the stated form uses three variables. A fixed number
of further affine modular predicates or fixed-scale carries can be
encoded with a fixed number of additional quotient variables, so the
same style of argument remains polynomial with constants depending on
that fixed number. A sequence of $r$ carries can instead require
dimension growing with $r$; the fixed-dimensional theorem does not give
a uniform polynomial bound when $r=O(h)$.

The same limitation is visible in short-function closure.
[Barvinok--Woods, Theorem 3.6 and Corollary 3.7](https://www2.oberlin.edu/faculty/kwoods/research/gf-jams.pdf)
fix the denominator index for Hadamard intersection, and fix both index
and number of input sets for general Boolean combinations. Their
intersection bound permits index growth. Repeated use therefore needs
an additional size/index bound, not just a citation of closure under one
intersection.

The bundled correction with $H<K$ in the completion note contains a
varying inverse in its correlated carry predicate. It is not the fixed
scale used in the three-dimensional encoding here. No linear-polytope
encoding or cheap repeated closure for that case is inferred.

This supplies an exact polynomial acquisition primitive for **one**
single-scale carry. A compact joint representation for all recursively
acquired corrections, their coefficient certificates and their expected
total processing cost remains a separate objective. No numerical call
accompanies this note. The integer index/range, exact modular bands and
auxiliary-quotient uniqueness are now checked in `SingleCarryLattice`;
its [scope note](single-carry-lattice-formalization.md) distinguishes these
lemmas from the ordinary global bijection and generating-function proof.
