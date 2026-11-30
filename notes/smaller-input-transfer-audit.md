# Two proposed transfers to smaller integer inputs

This working audit tests two concrete ways of using a factorer on
approximately half-size operands. Neither calculation establishes a
complete factoring recurrence. The first needs a different arithmetic
source; the second still needs a conic certificate at the original
modulus. These conclusions concern the constructions below.

## 1. Nearby squares give short norms, but not their relations

Let $`N=pq`$ for distinct odd primes, and let $`R`$ be the
canonical representative of a uniform element of the square subgroup
of $`(\mathbb Z/N\mathbb Z)^\times`$. Handle integer-square
$`R`$ separately. Otherwise put

$$
 a=\lfloor\sqrt R\rfloor,\qquad
 \theta=\sqrt R,\qquad
 \gamma_j=a+j+\theta,\qquad 1\le j\le M.
$$

Their positive integer norms satisfy

$$
 D_j=(a+j)^2-R,\qquad
 0<D_j\le2M\sqrt N+M^2.
$$

For $`M\le\sqrt N`$, every norm therefore has at most
$`n/2+\log_2M+O(1)`$ bits. Factoring all the norms with an
auxiliary algorithm $`A`$ costs at most

$$
 M\,\overline T_A\bigl(\lceil n/2\rceil+
                   \lceil\log_2(M+1)\rceil+O(1)\bigr)
       +\mathrm{poly}(M,n)
$$

in mean. This is a real smaller-input operation.

Its role is limited by the actual prime ideals. Suppose a rational
prime $`\ell>M-1`$ occurs to odd exponent in $`D_j`$.
The norm formula then gives a prime ideal $`\mathfrak p`$
over $`\ell`$ at which $`\gamma_j`$ has odd valuation.
No other $`\gamma_i`$ can lie in this ideal: otherwise

$$
                \gamma_i-\gamma_j=i-j\in\mathfrak p
$$

would imply $`\ell\mid i-j`$, contrary to
$`0<|i-j|\le M-1`$. Hence every global square parity
of this list has zero coefficient at position $`j`$.
This argument takes place in the maximal order and needs no exception
for primes dividing a written-order index or the discriminant.

In particular, a nonzero global square kernel requires at least one
$`D_j`$ whose squarefree part is supported on primes at most
$`M-1`$. Factoring $`D_j`$ acquires the test for that
condition, not a parameter satisfying it. The
[quadratic two-pass algorithm](quadratic-squareclass-kernel.md)
already computes the complete square kernel in polynomial written work
without factoring those norms.

### The probability under this actual source

For $`X\ge1`$ and $`s>1/2`$, the number of positive
integers at most $`X`$ with $`M`$-smooth squarefree part is
at most

$$
 A(X,M)\le X^s\zeta(2s)\prod_{\ell\le M}(1+\ell^{-s}).
$$

Indeed write each integer uniquely as a squarefree product of those
primes times a square, and apply the bound $`1\le(X/d)^s`$
to $`d\le X`$ before summing.

Fix $`C\ge1`$ and $`M\le n^C`$. Choose
$`s=1-1/[2(C+1)]`$. Bounding the prime sum by the integer sum gives

$$
 \log\prod_{\ell\le M}(1+\ell^{-s})
 \le\sum_{m\le M}m^{-s}
 \le O_C(\sqrt n).
$$

Take $`X=3M\sqrt N`$. There are at most
$`M(\sqrt N+1)`$ choices of $`(a,j)`$, and each
$`(a,j,D_j)`$ determines $`R`$. The square subgroup
has at least $`N/9`$ elements. Consequently

$$
 \Pr(\text{nonzero global square kernel})
 \le N^{-1/[4(C+1)]+o(1)}+O(N^{-1/2}).
$$

The last term covers integer-square representatives. The same estimates
are uniform for $`M\le n^{g(n)}`$, $`g(n)\ge1`$ and
$`g(n)^2=o(\sqrt n)`$: the Euler-product error is
$`O(g(n)\sqrt n)`$, while the main negative exponent is of
order $`n/g(n)`$. Thus the kernel probability is at most
$`\exp(-\Omega(n/g(n)))`$ in that range. This includes
$`g(n)=O(\log^{\ast}n)`$.

There is also a specialization issue. The map
$`\theta\mapsto h`$ for the retained $`h^2=R\pmod N`$
uses the retained root; it is not a public map supplying independent
roots of the atom images $`a+j+h`$. In this quadratic field
the only roots of $`R`$ are $`\pm\theta`$.
Their specializations are exactly $`\pm h`$.

The alternative quadratic algebra $`\mathbb Q[T]/(T^2-D)`$,
where $`D=B^2-R`$, does not repair a single-row transfer.
For $`u,v\in\mathbb Q`$, a square
$`(u+vT)^2=B+T`$ requires

$$
 u^2+Dv^2=B,\qquad 2uv=1,\qquad
              4u^4-4Bu^2+D=0.
$$

The last equation, as a quadratic in $`u^2`$, has discriminant
$`16R`$. The coefficient comparison also applies in the formal
algebra $`(\mathbb Z/N\mathbb Z)[T]/(T^2-D)`$ and retains the
original modular root problem. It is not a comparison after substituting
just one scalar root of $`D`$. This formulation also covers
square $`D`$, when the rational algebra is not a field. The existing
[Lean norm-necessity theorem](../formalization/Wimmelbilder/QuadraticSquareExtraction.lean)
proves the underlying scalar norm-square implication; the nearby-window
valuation and counting arguments above are ordinary proofs.

## 2. Class halving: the short coefficient is not the missing certificate

Let $`Q`$ be a primitive positive-definite form, in the
even-discriminant convention

$$
 Q(X,Y)=aX^2+2bXY+cY^2,\qquad ac-b^2=N,\qquad
                           \gcd(a,N)=1.
$$

Reduction bounds $`a`$ and $`|b|`$ by a constant times
$`\sqrt N`$. It does not give this bound for $`c`$:
the principal form $`(1,0,N)`$ is already a counterexample.
A proposal factoring all three coefficients on half-size inputs needs
an additional balanced-coefficient invariant.

A primitive integer square representation $`Q(x,y)=z^2`$,
with $`z>0`$ after changing its sign if needed,
would give

$$
 U=ax+by,\qquad U^2+Ny^2=az^2.
$$

It necessarily has $`\gcd(z,N)=1`$. For if $`p\mid z`$
with $`p\mid N`$, then $`p\mid U`$. Squarefreeness
of $`N`$ forces $`p\mid y`$ from the displayed equation,
and $`p\nmid a`$ then forces $`p\mid x`$. This contradicts
primitiveness. Thus the point supplies the root

$$
                           (U/z)^2=a\pmod N.
$$

There is a factor-or-root version without squarefreeness. More generally
suppose the supplied primitive point satisfies

$$
u=Ax+By,\qquad
u^2+mNy^2=Cz^2,\qquad
\gcd(A,N)=\gcd(m,N)=\gcd(x,y)=1,\qquad N>1.
$$

Compute $`g=\gcd(z,N)`$. If $`g=1`$, an extended-gcd inverse
gives $`(u/z)^2=C\pmod N`$. If $`1<g<N`$, it is already
a proper factor. It remains to handle $`g=N`$.
Then $`N\mid z`$ and the conic gives $`N\mid u^2`$,
so $`d=\gcd(u,N)>1`$. If $`d=N`$ as well, writing
$`u=Nu_0`$ and $`z=Nz_0`$ gives

$$
my^2=N(Cz_0^2-u_0^2).
$$

Since $`m`$ is coprime to $`N`$, we obtain $`N\mid y^2`$.
Any prime divisor of $`N`$ then divides both $`y`$ and
$`u`$, hence also $`x`$, contradicting primitivity.
Thus $`1<d<N`$ in this last branch. The two gcds give a proper
factor or an invertible denominator for every $`N>1`$.

The two
[Lean readout theorems](../formalization/Wimmelbilder/ConicPrimitiveReadout.lean)
derive these actual gcd alternatives and the residue-ring root identity.
Their [scope and checks](conic-primitive-readout-formalization.md) keep
point acquisition separate. The operations have polynomial cost in the
written point and equation; no bound on the cost of finding that point
is inferred. This also covers the known multipliers in the
[arbitrary-order source](all-order-class-source.md).

For an odd positive denominator $`z`$, the supplied point gives a particularly
simple polynomial halving construction. Complete $`(x,y)`$
to a determinant-one basis. The transformed
form has coefficients $`(z^2,B,C)`$ in the convention with
middle term $`BXY`$. The form $`(z,B,zC)`$ squares to
it. Equivalently, for $`\tau=(-B+\sqrt{-4N})/2`$,

$$
                       (z,\tau)^2=(z^2,\tau).
$$

The reverse ideal inclusion follows from
$`\tau^2+B\tau+z^2C=0`$ and a Bézout identity for
$`z,B`$. Their gcd is one: an odd common prime would divide
the discriminant and $`N`$, while $`z`$ is odd and
coprime to $`N`$. No factorization of $`z`$ is required.
This particular ideal formula is not asserted for even $`z`$;
the modular root conclusion above does not need that restriction.

The classical algorithms inspected here acquire more than the
factorization of the short coefficient $`a`$.
[Bosma–Stevenhagen, Section 6, pp. 306–309](https://www.numdam.org/item/JTNB_1996__8_2_283_0.pdf)
construct the ternary completion using square roots modulo the known
prime powers of the discriminant. Principal-genus membership promises
their existence but does not provide them.
[Cremona–Rusin, Section 2](https://johncremona.github.io/papers/conics.pdf)
give a factorization-free reduction after a full solubility certificate
is supplied. Here that certificate includes a root of $`a`$
modulo the original $`N`$; the other congruence,
$`b^2\equiv-N\pmod a`$, was already available.
The original conic has the symmetric matrix

$$
 \begin{pmatrix}a&b&0\\b&c&0\\0&0&-1\end{pmatrix},
 \qquad \det=-N.
$$

The original-modulus input is therefore not an artifact of diagonalization.

Providing an already known class half does give a rational conic point.
The existing [exact denominator audit](https://github.com/1337isnot1337/integer-factoring/blob/91130d2ede751a98f65388d6b02da06c67377559/research/conic-denominator-descent.md)
shows why this does not supply a new half independently: for the
admissible denominators considered there, its rational parametrization
returns the old half or its unhelpful ambiguous twist
(when that twist exists), unless a cancellation gcd already factors
$`N`$.

These calculations leave two precise alternatives for a next
construction: change the norm source so that useful prime-ideal support
is actually shared, or acquire a conic certificate independently of
the supplied half using a proved smaller-input operation. The inspected
norm-factorization and conic-reduction steps alone supply neither.

The separate [factored-norm disclosure calculation](factored-norm-disclosure.md)
tests whether the saved source's already-factored norm can supply a
useful partial certificate. Its reconstruction has polynomial mean
work, but its actual alternative-half probability is too small.
That source-specific count stays in the working notes.
