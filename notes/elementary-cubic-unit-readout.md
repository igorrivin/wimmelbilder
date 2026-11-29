# An elementary exact reader for two cubic norm-one units

Two acquired norm-one global units in one cubic field with one real
embedding admit an exact odd-coefficient relation in polynomial bit
work. A short logarithmic separation argument bounds the size of a
collision search; the algorithm itself uses only exact field
arithmetic. It does not compute real logarithms, a fundamental unit,
a regulator or a class group, and the proof does not need Dirichlet's
unit theorem.

The required common field and its one-real-embedding signature are
inputs to this operation. The [flexible-scale source](flexible-scale-unit-source.md)
acquires one pair unit, but does not yet acquire two independently
seeded units in the same field with that signature.

## 1. Acquired inputs and height bounds

Supply an explicitly represented cubic number field $K$ with exactly
one real embedding, and two elements $\eta_1,\eta_2\in K$ that are
global units of norm one. Their exact common field coordinates are
part of the input. Irreducibility and the real-root count of the
defining cubic are checked by exact polynomial arithmetic.

The unit claims can be certified directly: compute the two
characteristic polynomials of multiplication on $K$ and verify that
they are monic integer polynomials with constant coefficient $-1$.
These conditions imply integrality, norm one and an explicit
integer-polynomial inverse for each element. This also covers the
element $1$, whose characteristic polynomial is $(T-1)^3$.
All these computations have polynomial bit cost in the supplied
field and element coordinates.

Let $C\ge1$ be the maximum absolute coefficient in these two
polynomials, and put

$$
                  B=\mathrm{bitlength}(1+C),
                  \qquad E=132B+1.
$$

The reverse characteristic polynomials, with sign adjusted to be
monic, certify the inverses and have the same coefficient bound.
The elementary Cauchy root bound consequently gives, for the unique
real embedding $\sigma$,

$$
       (1+C)^{-1}\le\sigma(\eta_i)\le1+C,
       \qquad |\log\sigma(\eta_i)|\le B.
$$

The real images are positive: norm one equals the real image times
the squared modulus of a complex image. The root bound follows,
for example, by comparing the leading term of a monic polynomial
at $|z|>1+C$ with the geometric sum of all its other terms.
No real approximation is needed to acquire $B$ or $E$.

## 2. A uniform separation for all nontrivial norm-one units

Let $\varepsilon\ne1$ be any norm-one global unit in this field.
It has degree three over $\mathbb Q$. Indeed the degree divides
three, while a rational global unit is $\pm1$ and norm one at
odd degree excludes $-1$.

After replacing $\varepsilon$ by its inverse if necessary, its
real image is $x>1$. Its monic minimal polynomial is

$$
                         f(T)=T^3-A T^2+B_0T-1
                         \quad(A,B_0\in\mathbb Z).
$$

If $1<x<2$, its complex conjugates $z,\bar z$ have
$|z|=x^{-1/2}$. Hence

$$
 |A|=|x+z+\bar z|<4,
 \qquad
 |B_0|=|x(z+\bar z)+z\bar z|
                         \le2\sqrt x+x^{-1}<4.
$$

The integer $f(1)$ is nonzero because $f$ is irreducible. The
literal difference identity is

$$
 f(x)-f(1)
    =(x-1)\bigl(x^2+x+1-A(x+1)+B_0\bigr).
$$

The second factor has absolute value less than
$7+12+4=23<32$. Since $|f(1)|\ge1$, this proves
$x-1>1/32$. Therefore

$$
 \log x\ge\log(33/32)\ge1/33.
$$

The last inequality follows from
$\log(1+t)\ge t/(1+t)$ for $t\ge0$.
When $x\ge2$, the same lower bound is immediate.
Applying this to a ratio proves that any two distinct norm-one
global units have real logarithms separated by at least $1/33$.
The real embedding is injective, so equality of the real images
would already be equality in $K$.

This argument also proves the needed torsion statement directly:
a finite-order norm-one unit has positive real image, hence real
image one and is itself one.

## 3. Exact collision acquisition

Form all the actual field elements

$$
                 \eta_1^a\eta_2^b,
                 \qquad 0\le a,b\le E.
$$

Their real logarithms lie in $[-2EB,2EB]$. The separation lemma
permits at most $132EB+1$ distinct values in this interval.
But

$$
                (E+1)^2>132EB+1
                \qquad(E=132B+1).
$$

There is therefore a collision at two distinct exponent pairs.
Precompute the powers and compare the resulting exact coordinate
vectors to acquire it. No supplied relation oracle or numerical
logarithm comparison is used.

Subtracting the two exponent pairs gives a nonzero integer vector
$(a_0,b_0)$ with $|a_0|,|b_0|\le E$ and
$\eta_1^{a_0}\eta_2^{b_0}=1$.
Let $g=\gcd(|a_0|,|b_0|)>0$ and set
$e_1=a_0/g$, $e_2=b_0/g$. Then

$$
 (\eta_1^{e_1}\eta_2^{e_2})^g=1.
$$

The torsion statement above shows that the expression inside
parentheses is one. Thus the acquired primitive relation is

$$
             \eta_1^{e_1}\eta_2^{e_2}=1,
             \qquad \gcd(|e_1|,|e_2|)=1.
$$

At least one coefficient is odd. If either input unit is one,
its one-coordinate relation can instead be returned immediately.

There are $O(B^2)$ products. At fixed degree, reducing a product to
the supplied field basis is rational arithmetic of polynomial bit
cost. Exponents are $O(B)$, so the numerator and denominator lengths
of all products grow only polynomially in the full input length.
Sorting canonical rational coordinate vectors, or comparing all
pairs, remains polynomial. The final relation is verified exactly,
using the acquired polynomial inverses for negative exponents.
The numerical coefficient bound $C$ may be large; the algorithm's
work depends polynomially on its bit length through $B$.

## 4. Applying the relation to two complete saved seeds

For the factoring application let $N$ have two distinct odd prime
factors. Supply one common ring map to $\mathbb Z/N\mathbb Z$
on the ring generated by both acquired units. Let their images be
the corrected released squares $R_1,R_2$, and let $h_1,h_2$ be
their saved square roots. All public corrections are already
acquired, as in the [prime-coordinate source](prime-coordinate-private-source.md)
and the flexible-scale source.

Require that, conditional on the complete public construction
transcript, the two saved roots are independent and each uniform
on its full four-element root fiber. The public collision algorithm
does not inspect these roots, so its coefficients $e_1,e_2$ are
fixed under this conditioning. Form

$$
                          z=h_1^{e_1}h_2^{e_2}\pmod N.
$$

Every inverse is legal because the saved roots are units. The
literal relation and the common map imply $z^2=1$. Since at least
one exponent is odd, varying that saved root permutes the entire
four-element sign fiber. Thus $z$ is uniform among the four square
roots of one. Exactly two give a proper factor through
$\gcd(z-1,N)$, so the conditional success probability is $1/2$.
This readout and all exact relation acquisition cost polynomial
bit work in the acquired input.

The conclusion does not identify independently sampled fields,
does not infer the one-real-embedding signature from coefficient
height, and does not provide two fresh saved-root fibers from one
seed. The remaining source task is to acquire the common field,
its two norm-one units with the stated whole-seed incidence, and
their common map at a proved cost. This note closes the reader
given that source; it does not assert a new complete factoring
bound or a formal verification of the complexity proof.
