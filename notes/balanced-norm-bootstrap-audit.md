# Exact norm criteria for the balanced degree-thirteen menu

This working note analyzes the actual finite menu in the
[balanced two-block source](balanced-two-block-unramified-source.md).
It gives complete square criteria and their written sizes. It does not
give a lower bound for menu coverage or a new complete factoring bound.
In particular, constructing a norm certificate subject to the source's
simple modular root already constructs a square root modulo the original
input. That operation is not itself a smaller-input recursive call.

Retain the source's guarded branch with $`N=pq`$ for distinct odd primes,
$`n=\mathrm{bitlength}(N)`$, and four distinct unit prime nodes. Write

$$
 A=(X-z)^2-b^2,\qquad B=(X-z)^2-a^2=A+c,
 \qquad c=b^2-a^2>0,\qquad M=ab.
$$

Here $`a,b`$ are the acquired positive half-gaps, both divisible by eight;
$`2ab`$ is a unit modulo $`N`$. All nodes lie in $`(0,N)`$, and
$`z+b<N`$. The auxiliary prime $`\ell`$ avoids $`NM`$ and every node
difference, and has polynomial numerical size. A returned field has

$$
 F=a^2-A+AB^2H,\qquad \deg H=7,
 \qquad F(0)=0\pmod N,\qquad F'(0)\in(\mathbb Z/N)^\times.
$$

Both $`F`$ and $`H`$ are monic; $`F`$ is irreducible modulo $`\ell`$,
hence irreducible over $`\mathbb Q`$. Put
$`K=\mathbb Q(\alpha)`$, $`F(\alpha)=0`$. The two acquired classes are
$`A(\alpha)`$ and $`B(\alpha)`$. The node targets are $`a^2`$ at
both roots of $`A`$ and $`b^2`$ at both roots of $`B`$.

## 1. The exact canonical menu, including the derivative correction

Put $`J=\ell M`$ and write $`H=X^7+\sum_{j=0}^6 h_jX^j`$.
For fixed acquired anchors and $`\ell`$, the field-returning members of
the original $`\ell^7`$ menu are exactly the integer polynomials satisfying
the following conditions, for one $`e\in\{0,1\}`$:

$$
 H\equiv AX^5\pmod M,\qquad
 0\le h_j<J\ (2\le j\le6),\qquad
 eJ\le h_1<(e+1)J,
$$

$$
 -JN\le H(N)<0,\qquad F(0)=0\pmod N,
 \qquad \gcd(F'(0),N)=1,
$$

and $`F\bmod\ell`$ is irreducible. If $`e=1`$, also require

$$
                 F'(0)-J A(0)B(0)^2=0\pmod N.
$$

For $`e=0`$ the displayed derivative-unit condition is the original
derivative test. For $`e=1`$, the last equality says that the original
derivative was zero modulo the whole input, so the prescribed addition
of $`JX`$ was made. A proper derivative gcd is an earlier factor exit,
not a field-returning member.

To verify sufficiency as well as necessity, subtract $`eJX`$, and replace
the constant coefficient by its unique representative in $`[0,JN)`$.
Its representative modulo $`J`$ is the canonical coefficientwise CRT
lift. The remaining multiple of $`J`$ is exactly the unique root
correction $`Jc_0`$, $`0\le c_0<N`$, since $`JA(0)B(0)^2`$ is a unit
modulo $`N`$. The test above selects precisely the source's derivative
branch. Finally $`-JN\le H(N)<0`$ selects exactly the constant shift
by $`JN(1+\lfloor H_{\mathrm{pre}}(N)/(JN)\rfloor)`$.
Reduction modulo $`\ell`$ recovers the corresponding monic
$`\bar H`$. Thus these are constraints on the actual canonical lifts,
not on an arbitrary family with the same finite-field reduction.

The constraints give explicit polynomial written sizes. For $`N\ge3`$,
$`J\le\ell N^2`$ and

$$
 |h_0|\le N^7+2J\sum_{j=1}^6N^j+JN\le5\ell N^8,
 \qquad \|H\|_1\le7\ell N^8.
$$

Since $`\|A\|_1,\|B\|_1\le(N+1)^2`$, a convenient bound is

$$
                       \|F\|_1\le10\ell(N+1)^{14}.
$$

Every coefficient therefore has $`O(n+\log\ell)=O(n)`$ bits.
Enumerating the whole $`\ell^7`$ menu and applying the existing
fixed-degree square tests is polynomial work. Whether that particular
menu contains a useful member is still an arithmetic event.

## 2. The restricted polynomial norm parametrization

For arbitrary rational polynomials $`T,U`$, put

$$
 P=a+ABT,\qquad Q=1+aBT+B^2U,
$$

$$
 H_{T,U}=(A-a^2)T^2-2U-2aBTU-B^2U^2.
$$

Direct expansion gives the actual identity

$$
                     P^2-AQ^2=a^2-A+AB^2H_{T,U}.
$$

For $`\deg T\le3`$ and $`\deg U\le2`$, write their leading
coefficients as $`t_3,t_2,u_2,u_1`$. A monic degree-seven
$`H_{T,U}`$ requires $`t_3\ne0`$, a sign
$`\varepsilon\in\{1,-1\}`$, and the exact equations

$$
 u_2=\varepsilon t_3,\qquad
 2t_3\bigl(t_2-\varepsilon u_1+(z-\varepsilon a)t_3\bigr)=1.
$$

Consequently integer $`T,U`$ cannot give the required monic polynomial.
If all their coefficients have denominator dividing a fixed $`2^s`$,
the two factors in the last equation give integers $`k,l`$ satisfying
$`kl=2^{2s-1}`$. This constrains the possible leading coefficients but
does not acquire the remaining equations, canonical intervals, modular
root or irreducibility. With polynomial-bit coefficients all these
equations can be written and checked in polynomial work.

This ansatz is only sufficient. At each root of $`B`$ it fixes
$`(P,Q)=(a,1)`$. A general norm representation allows the two independent
conic values $`P^2+cQ^2=b^2`$ there. The complete criterion below restores
that freedom; it does not assert that the restricted ansatz covers it.

## 3. A complete conic criterion and legal denominators

Define the integral reciprocal polynomial

$$
 G_A(t)=2^{13}t^{13}
       F\left(z+\frac b2(t+t^{-1})\right)\in\mathbb Z[t].
$$

It has degree twenty-six, with leading and constant coefficients
$`b^{13}`$. Then the following are equivalent:

1. $`A(\alpha)`$ is a square in $`K`$.
2. $`G_A`$ factors over $`\mathbb Q`$ as two distinct reciprocal
   irreducible factors of degree thirteen.
3. There are $`P,Q\in\mathbb Q[X]`$, of degrees at most seven and six,
   with $`P^2-AQ^2=F`$.

Moreover, on this event such $`P,Q`$ can be chosen with common
denominator dividing $`2^7b^7`$ and with $`O(n)`$-bit numerators.
That denominator is already an acquired unit modulo $`N`$.

For the first equivalence, given $`\beta^2=A(\alpha)`$ put

$$
 t=\frac{\alpha-z+\beta}{b},\qquad
 t^{-1}=\frac{\alpha-z-\beta}{b}.
$$

The inverse formulas recover $`\alpha`$ and $`\beta`$ from $`t`$.
Thus $`\mathbb Q(t)=K`$ has degree thirteen. The roots $`t`$ and
$`t^{-1}`$ cannot be conjugate over $`\mathbb Q`$: a conjugacy between
them would fix $`\alpha=z+b(t+t^{-1})/2`$, hence all of $`K`$, and
would force $`t=t^{-1}`$. That would put $`\alpha`$ at an $`A`$ node,
contrary to its nonzero target. This gives two distinct degree-thirteen
factors. Conversely, a root of any degree-thirteen factor recovers
$`\alpha`$ and $`\beta=b(t-t^{-1})/2`$ in a degree-thirteen field,
proving the square. If there is no square, adjoining $`\beta`$ instead
gives a degree-twenty-six field generated by $`t`$, so $`G_A`$ is
irreducible.

Here is also a complete norm representation with controlled denominators.
Choose a primitive integer degree-thirteen factor $`g`$ and put
$`g^*(t)=t^{13}g(t^{-1})`$. Gauss's lemma gives

$$
                 G_A=d\,g g^*,\qquad d\in\mathbb Z_{>0}.
$$

Positivity of $`d`$ follows by evaluating at $`t=1`$. Indeed,

$$
                    d\,g(1)^2=2^{13}a^2,
                    \qquad g(1)\mid2^6a.
$$

The Laurent polynomial $`\eta=t^{-6}g(t)`$ has powers from minus six
through seven and satisfies

$$
              \eta(t)\eta(t^{-1})=\frac{2^{13}}d F(X).
$$

In the rational conic ring $`Y^2=A(X)`$, substitute
$`t=(X-z+Y)/b`$ and $`t^{-1}=(X-z-Y)/b`$. Reduce every power of
$`Y`$ using its defining equation. Then

$$
                       \frac a{g(1)}\eta=P+YQ
$$

has the required degrees and norm exactly $`F`$. The Laurent powers
give denominators dividing $`b^7`$, and $`g(1)\mid2^6a`$ gives at
most another $`2^6`$. The stated $`2^7b^7`$ is a safe common bound.
In particular, no unacquired denominator prime is introduced. This
bound does not say that denominators containing only a fixed power of
two always suffice.

Conversely a norm identity gives
$`(P(\alpha)/Q(\alpha))^2=A(\alpha)`$. Its denominator is nonzero:
$`\deg Q<13`$ and $`Q=0`$ would make the odd-degree $`F`$ a square
polynomial.

For sizes, the substitution has Laurent coefficient norm at most $`N`$,
so

$$
                 \|G_A\|_1\le2^{13}N^{13}\|F\|_1.
$$

A primitive factor's leading coefficient divides $`b^{13}`$.
The elementary root bound for $`G_A`$ therefore bounds its coefficient
norm by $`N^{13}(2+\|G_A\|_1)^{13}`$. This has $`O(n)`$ bits;
the fixed-degree substitutions above retain that bound. A positive
output of the existing square test also acquires $`g`$ directly: form
$`t`$ in $`K`$, compute its degree-thirteen characteristic polynomial,
and clear it to a primitive integer polynomial. There is no search over
exponentially many rational coefficients in this certificate acquisition.

The complete $`B`$ criterion is identical with $`a,b`$ exchanged:
use $`z+a(t+t^{-1})/2`$ and the safe denominator $`2^7a^7`$.

## 4. The simple modular root itself acquires the public square root

The denominator conclusion is stronger than a gcd alternative. It is
an identity over any commutative ring. Suppose

$$
 p^2=A_0q^2,\qquad
 d=2pp'-A'_0q^2-2A_0qq'
$$

and $`d`$ is a unit. Define

$$
 u=2p'd^{-1},\qquad w=(-A'_0q-2A_0q')d^{-1}.
$$

Then $`pu+qw=1`$. Squaring this acquired Bezout identity gives

$$
 1=q\bigl(A_0q u^2+2puw+q w^2\bigr).
$$

Thus $`q`$ is necessarily a unit, with the displayed inverse, and
$`pq^{-1}`$ is an acquired square root of $`A_0`$. No primality,
squarefreeness or local factorization is needed for this ring identity.

Apply it in $`\mathbb Z/N`$ to a norm identity $`P^2-AQ^2=F`$:
$`p=P(0)`$, $`q=Q(0)`$, $`d=F'(0)`$. The rational coefficients
specialize legally on the denominator chart in Section 3. The source
already makes $`d`$ a unit. Hence a valid completed norm certificate
automatically gives $`Q(0)`$ a unit and gives a public square root of
$`A(0)`$ on the original $`N`$. In particular, a proper gcd of
$`Q(0)`$ cannot occur on such a certificate either. If a proposed
coefficient construction delegates this last root requirement to a root
oracle, that oracle is being called on $`N`$, not on a shorter input.
The same argument applies to the $`B`$ branch.

Planting a saved private root into this certificate does not supply a
new comparison bit. More precisely, suppose a construction enforces
$`h=P(0)/Q(0)`$, where $`h`$ is the retained square root of the block
image. In $`K`$, its constructed root is
$`\beta=P(\alpha)/Q(\alpha)`$. Any subsequently extracted root
$`\beta'`$ of the same element satisfies $`\beta'=\beta`$ or
$`\beta'=-\beta`$, since $`K`$ is an integral domain. A common legal
ring of definition and specialization preserve that single global sign,
so the later modular root is $`h`$ or $`-h`$. Comparing it with the
planted root cannot give a proper factor. This uses a homomorphism on
the ring of definition, not a purported field homomorphism from
characteristic zero into $`\mathbb Z/N`$.

Here a common public ring is
$`\mathbb Z[\alpha,1/F'(\alpha)]`$: every integral square root under
discussion lies in it by the trace-dual identity in Section 5, and its
map at $`\alpha=0`$ is legal because $`F'(0)`$ is a unit. An unrelated
map chosen using private CRT signs is outside this conclusion.

Keeping $`P,Q`$ private and publishing only $`F`$ does not restore the
lost relative sign: the public fixed-degree square extraction still
recovers a root equal to that same algebraic root up to global sign.
For the actual original-seed row, first apply the source's known
factor $`v`$ (or $`v^2`$ for a product) so that the compared quantities
refer to the same block image. The conclusion concerns this planted
row, not every other possible relation in the field. A construction
using the saved root would need a separate transcript-law argument;
it cannot inherit the original full-fiber law merely by hiding its
certificate.

## 5. The product branch has a different complete equation

Let $`C=AB`$. The curve $`Y^2=C(X)`$ has four distinct branch points
and genus one. The conic Laurent argument does not prove that a product
square always has a constant-quotient identity $`P^2-CQ^2=cF`$.
Such an ansatz is only a sufficient family unless its extra divisor
condition is established.

There is nevertheless an exact, complete integral coefficient system:

$$
 C(\alpha)\text{ is a square in }K
 \quad\Longleftrightarrow\quad
 S^2-C(F')^2=FT
$$

for some $`S,T\in\mathbb Z[X]`$ with
$`\deg S\le12`$ and $`\deg T\le15`$. Necessity can be proved
directly by the monogenic trace-dual identity. If
$`\beta^2=C(\alpha)`$, then $`\beta`$ is integral. With all thirteen
embeddings indexed by $`j`$, put

$$
                  S(X)=\sum_j\beta_j\frac{F(X)}{X-\alpha_j}.
$$

Each coefficient is a Galois-invariant algebraic integer, hence an
integer, and $`S(\alpha)=F'(\alpha)\beta`$. Monic division gives
the displayed integer $`T`$ and its degree bound. Conversely, the
identity gives $`\beta=S(\alpha)/F'(\alpha)`$, since the irreducible
characteristic-zero polynomial is separable.

These certificates have $`O(n)`$-bit coefficients for the actual menu.
For example, with $`H_F=\|F\|_1`$, every conjugate satisfies
$`|\alpha_j|\le1+H_F`$ and
$`|\beta_j|\le(1+H_F+N)^2`$. The displayed interpolation bounds

$$
          \|S\|_1\le13(1+H_F+N)^2(2+H_F)^{12};
$$

fixed-degree monic division similarly bounds $`T`$. The existing square
test acquires these coefficients on its positive branch. At the actual
source root, they give the legal public certificate

$$
             \left(\frac{S(0)}{F'(0)}\right)^2=A(0)B(0)\pmod N.
$$

This is a precise product-coverage equation, not a way to acquire its
solutions at a proved positive rate. Planting the retained product root
through this equation has the same global-sign issue as in Section 4.

There is also no further square-character gain at the calibration prime.
Every irreducible menu member already satisfies

$$
 \mathrm{Norm}_{\mathbb F_{\ell^{13}}/\mathbb F_\ell}
       A(\bar\alpha)=a^4,\qquad
 \mathrm{Norm}_{\mathbb F_{\ell^{13}}/\mathbb F_\ell}
       B(\bar\alpha)=b^4.
$$

The quadratic character of an element of a finite field equals that of
its norm. Thus both classes and their product are squares over
$`\mathbb F_{\ell^{13}}`$ for every accepted irreducible reduction.
In particular the two conic pullbacks always split into two
degree-thirteen factors modulo $`\ell`$. The unsupplied count is how
often the canonical integer lifts have the rational factors of
Section 3, or the integral product certificate above. Local square
solvability at this particular $`\ell`$ does not distinguish them.

## 6. What would constitute an actual exponent bootstrap

The [one-point acquisition theorem](planted-point-exponent-transfer.md)
has the uniform component cost

$$
 P(n)\bigl(1+\overline T_A(C\sqrt{n\log n})\bigr)
$$

for a correct complete auxiliary factorer $`A`$, after harmless integer
rounding and a fixed change of $`C`$. It returns a planted point and a
field record, or an earlier factor. It does not return a useful shared
relation with a paid success rate.

A complete self-composable algorithm satisfying

$$
 T(n)\le P(n)\bigl(1+T(\lceil C\sqrt{n\log n}\rceil)\bigr)
$$

uniformly over its recursive inputs would already have polynomial
expected work. Indeed, beyond a fixed threshold the child size is at
most $`n^{3/4}`$. Along a recursive chain the sum of the logarithms of
the input sizes is at most $`4\log n+O(1)`$; multiplying the polynomial
overheads and summing the at most $`O(\log\log n)`$ levels is therefore
polynomial. The finite smaller inputs use the fixed base algorithm.

The current norm parametrizations do not establish that recurrence.
The actual canonical menu has polynomial size and polynomial tests,
but its useful coverage count remains open. Conversely, completing a
norm parametrization by requesting its modular square root requests a
root at the original input size, while enforcing it with the saved root
spends the corresponding comparison bit. These are exact statements
about the described constructions. They are not a probability
impossibility theorem for the balanced source, a lower bound for all
factoring algorithms, or an exclusion of a different public
coefficient acquisition method.
